<template>
  <div class="reviewer-page">
    <h1 class="reviewer-title">Review Audit</h1>
    <div v-if="loading" >
     
    </div>
    
    <div v-else-if="error" class="error-message">
      <p>{{ error }}</p>
      <button @click="fetchReviewTasks" class="btn-retry">Retry</button>
    </div>
    
    <div v-else-if="audits.length === 0" class="no-data">
      <p>No review tasks found</p>
    </div>
    
    <DynamicTable
      v-else
      :title="'Review Tasks'"
      :data="filteredAudits"
      :columns="columns"
      :filters="filters"
      :uniqueKey="'audit_id'"
      :showPagination="true"
      :defaultPageSize="10"
    >
      <!-- Policy Cell -->
      <template #cell-policy="{ row }">
        <div class="cell-content-wrapper">
          {{ row.policy || 'All Policies' }}
        </div>
      </template>
      <!-- Subpolicy Cell -->
      <template #cell-subpolicy="{ row }">
        <div class="cell-content-wrapper">
          {{ row.subpolicy || 'All Subpolicies' }}
        </div>
      </template>
      <!-- Business Unit Cell -->
      <template #cell-business_unit="{ row }">
        <div class="cell-content-wrapper">
          {{ row.business_unit || 'Not Specified' }}
        </div>
      </template>
      <!-- Review Status Cell -->
      <template #cell-review_status="{ row }">
        <div class="cell-content-wrapper">
          <select 
            v-model="row.review_status" 
            @change="updateReviewStatus(row)" 
            class="review-status-select"
            v-if="row.status === 'Under review' && row.review_status !== 'Yet to Start' && row.review_status !== 'In Review' && row.review_status !== 'Reject'"
          >
            <option value="Accept">Approved</option>
            <option value="Reject">Reject</option>
          </select>
          <span v-else-if="row.review_status === 'Yet to Start' && row.status === 'Under review'">
            <button 
              @click="startReview(row)" 
              class="btn-review"
              title="Start review process"
            >
              Start
            </button>
          </span>
          <span v-else-if="(row.review_status === 'In Review' || row.review_status === 'Reject') && row.status === 'Under review'">
            <button 
              @click="openReviewDialog(row)" 
              class="btn-review btn-in-progress"
              title="Edit review in progress"
            >
              Edit Review
            </button>
            <span v-if="row.approved_rejected === 'Rejected'" class="approved-rejected-badge rejected" style="display: block; margin-top: 5px;">
              Rejected
            </span>
          </span>
          <span v-else>{{ row.review_status === 'Accept' ? 'Approved' : row.review_status }}</span>
          <span v-if="row.approved_rejected && !(row.review_status === 'Reject' && row.status === 'Under review')" class="approved-rejected-badge" :class="getApprovedRejectedClass(row.approved_rejected)">
            {{ row.approved_rejected }}
          </span>
        </div>
      </template>
      <!-- Audit Status Cell -->
      <template #cell-status="{ row }">
        <div class="cell-content-wrapper">
          <span class="audit-status-badge" :class="getAuditStatusClass(row.status)">
            {{ row.status }}
          </span>
        </div>
      </template>
      <!-- Action Cell -->
      <template #cell-action="{ row }">
        <div class="cell-content-wrapper">
          <button 
            @click="navigateToAudit(row)" 
            class="btn-action"
            title="Open audit"
          >
            <i class="fas fa-eye"></i> Open
          </button>
          <button 
            v-if="isAIAudit(row)"
            @click="navigateToAIAuditUpload(row)" 
            class="btn-action btn-ai"
            title="AI Audit Document Upload"
          >
            <i class="fas fa-robot"></i> AI Upload
          </button>
        </div>
      </template>
    </DynamicTable>
  </div>
</template>

<script>
import { api } from '../../data/api';
import axios from 'axios';
import DynamicTable from '../DynamicTable.vue';
import { AccessUtils } from '@/utils/accessUtils';
import { API_ENDPOINTS } from '../../config/api.js';

export default {
  name: 'ReviewerPage',
  components: { DynamicTable },
  data() {
    return {
      audits: [],
      loading: true,
      error: null,
      searchQuery: '',
      statusFilter: '',
      businessUnitFilter: '',
      businessUnits: [],
      columns: [
        { key: 'audit_id', label: 'ID' },
        { key: 'framework', label: 'Framework' },
        { key: 'policy', label: 'Policy', slot: true },
        { key: 'subpolicy', label: 'Subpolicy', slot: true },
        { key: 'business_unit', label: 'Business Unit', slot: true },
        { key: 'auditor', label: 'Auditor' },
        { key: 'duedate', label: 'Due Date' },
        { key: 'status', label: 'Audit Status', slot: true },
        { key: 'review_status', label: 'Review Status', slot: true },
        { key: 'action', label: 'Action', slot: true },
      ],
      filters: [
        {
          name: 'statusFilter',
          label: 'Filter by Status',
          type: 'select',
          values: [
            { value: '', label: 'All Statuses' },
            { value: 'Yet to Start', label: 'Yet to Start' },
            { value: 'In Review', label: 'In Review' },
            { value: 'Accept', label: 'Accepted' },
            { value: 'Reject', label: 'Rejected' },
          ],
          defaultValue: '',
          filterFunction: (row, value) => !value || row.review_status === value
        },
        {
          name: 'businessUnitFilter',
          label: 'Filter by Business Unit',
          type: 'select',
          values: [
            { value: '', label: 'All Business Units' }
          ],
          defaultValue: '',
          filterFunction: (row, value) => !value || row.business_unit === value
        }
      ]
    };
  },
  computed: {
    filteredAudits() {
      let audits = this.audits;
      // Status filter (handled by DynamicTable filterFunction)
      // Search filter - search in framework, policy, auditor, business unit
      if (this.searchQuery) {
        const query = this.searchQuery.toLowerCase();
        audits = audits.filter(audit => {
          const searchFields = [
            audit.framework,
            audit.policy,
            audit.subpolicy,
            audit.business_unit,
            audit.auditor,
            audit.status,
            audit.review_status
          ].filter(Boolean).map(field => field.toLowerCase());
          return searchFields.some(field => field.includes(query));
        });
      }
      return audits;
    },
  },
  created() {
    this.fetchReviewTasks();
    this.fetchBusinessUnits();
  },
  methods: {
    async fetchReviewTasks() {
      this.loading = true;
      this.error = null;
      
      try {
        console.log('Fetching review tasks...');
        const response = await api.getMyReviews();
        this.audits = response.data.audits;
        console.log(`Fetched ${this.audits.length} review tasks`);
        // Push notification for successful fetch (optional, can be omitted if not needed)
      } catch (error) {
        console.error('Error fetching review tasks:', error);
        // Handle access denied errors
        if (AccessUtils.handleApiError(error, 'review tasks access')) {
          this.error = 'Access denied';
        } else {
          this.error = error.response?.data?.error || 'Failed to load review tasks. Please try again.';
        }
        await this.sendPushNotification({
          title: 'Review Tasks Load Failed',
          message: this.error,
          category: 'review',
          priority: 'high',
          user_id: 'default_user'
        });
      } finally {
        this.loading = false;
      }
    },

    async fetchBusinessUnits() {
      try {
        const response = await axios.get('/api/business-units/');
        this.businessUnits = response.data;
        
        // Update the business unit filter values
        const businessUnitFilter = this.filters.find(f => f.name === 'businessUnitFilter');
        if (businessUnitFilter) {
          businessUnitFilter.values = [
            { value: '', label: 'All Business Units' },
            ...this.businessUnits.map(bu => ({
              value: bu.value || bu.name,
              label: bu.value || bu.name
            }))
          ];
        }
      } catch (error) {
        console.error('Error fetching business units:', error);
      }
    },
    
    // Progress feature removed
    
    getApprovedRejectedClass(status) {
      if (status === 'Approved') return 'approved';
      if (status === 'Rejected') return 'rejected';
      return '';
    },
    
    getAuditStatusClass(status) {
      if (status === 'Completed') return 'audit-completed';
      if (status === 'Work In Progress') return 'audit-in-progress';
      if (status === 'Yet to Start') return 'audit-not-started';
      if (status === 'Under review') return 'audit-under-review';
      return 'audit-default';
    },
    

    
    startReview(audit) {
      // Change review status to 'In Review'
      audit.review_status = 'In Review';
      this.updateReviewStatus(audit);
      
      // Open the review dialog
      this.openReviewDialog(audit);
    },
    
    openReviewDialog(audit) {
      // Navigate to the ReviewTaskView component with the audit ID
      console.log(`Opening review for audit ${audit.audit_id}`);
      
      // If this was just updated to "Under review" status, add a query parameter
      // to indicate this is a fresh review
      const freshReview = audit.justUpdatedToUnderReview === true;
      
      if (freshReview) {
        console.log('This is a fresh review after status change, adding freshReview parameter');
        this.$router.push(`/reviewer/task/${audit.audit_id}?freshReview=true`);
      } else {
        this.$router.push(`/reviewer/task/${audit.audit_id}`);
      }
    },
    
    async updateReviewStatus(audit) {
      try {
        console.log(`Updating review status for audit ${audit.audit_id} to ${audit.review_status}`);
        
        // Flag to track if we just updated to "Under review" status
        let justUpdatedToUnderReview = false;
        
        // Check if the audit is not in 'Under review' status
        if (audit.status !== 'Under review') {
          console.log(`Audit status is currently ${audit.status}, updating to 'Under review' first`);
          
          // First update the audit status to 'Under review' using direct axios.post call
          // to avoid any method inconsistencies
          try {
            console.log(`Making direct POST request to ${API_ENDPOINTS.AUDIT_STATUS(audit.audit_id)}`);
            const statusResponse = await axios.post(API_ENDPOINTS.AUDIT_STATUS(audit.audit_id), {
              status: 'Under review'
            });
            console.log('Status update response:', statusResponse.data);
            
            // Update the local audit object
            audit.status = 'Under review';
            audit.justUpdatedToUnderReview = true; // Add flag to the audit object
            console.log('Audit status updated to Under review');
            justUpdatedToUnderReview = true;
          } catch (statusError) {
            console.error('Error updating audit status with direct axios:', statusError);
            console.error('Status code:', statusError.response?.status);
            console.error('Error message:', statusError.response?.data || statusError.message);
            
            // Try fallback to api.js implementation
            try {
              console.log('Trying fallback to api.updateAuditStatus...');
              const fallbackResponse = await api.updateAuditStatus(audit.audit_id, {
                status: 'Under review'
              });
              console.log('Fallback status update successful:', fallbackResponse.data);
              
              // Update the local audit object
              audit.status = 'Under review';
              audit.justUpdatedToUnderReview = true;
              console.log('Audit status updated to Under review via fallback');
              justUpdatedToUnderReview = true;
            } catch (fallbackError) {
              console.error('Both direct and fallback status update methods failed:', fallbackError);
              this.$popup.error(`Failed to update audit status. Please try again later. Error: ${fallbackError.message || 'Unknown error'}`);
              throw fallbackError;
            }
          }
        }
        
        // Prompt for review comments if status is being set to Reject
        let review_comments = '';
        if (audit.review_status === 'Reject') {
          review_comments = await this.$popup.comment('Please provide rejection comments:', 'Rejection Comments');
          if (review_comments === null) {
            // User cancelled the prompt, revert the status change
            this.fetchReviewTasks();
            await this.sendPushNotification({
              title: 'Review Rejection Cancelled',
              message: `Rejection for audit ID ${audit.audit_id} was cancelled by the user.`,
              category: 'review',
              priority: 'low',
              user_id: 'default_user'
            });
            return;
          }
        } else if (audit.review_status === 'Accept') {
          // Optionally prompt for approval comments
          review_comments = await this.$popup.comment('Please provide any approval comments (optional):', 'Approval Comments');
          if (review_comments === null) {
            // User cancelled the prompt, revert the status change
            this.fetchReviewTasks();
            await this.sendPushNotification({
              title: 'Review Approval Cancelled',
              message: `Approval for audit ID ${audit.audit_id} was cancelled by the user.`,
              category: 'review',
              priority: 'low',
              user_id: 'default_user'
            });
            return;
          }
        }
        
        const response = await api.updateReviewStatus(audit.audit_id, {
          review_status: audit.review_status,
          review_comments: review_comments
        });
        
        console.log('Review status updated successfully:', response.data);
        
        // Update the local audit object with the comments
        audit.review_comments = review_comments;
        
        // If accepted, update audit status to Completed
        if (audit.review_status === 'Accept' && response.data.audit_status) {
          audit.status = response.data.audit_status;
        }
        
        // Show success message
        this.$popup.success('Review status updated successfully!');
        await this.sendPushNotification({
          title: 'Review Status Updated',
          message: `Review status for audit ID ${audit.audit_id} updated to ${audit.review_status}.`,
          category: 'review',
          priority: 'medium',
          user_id: 'default_user'
        });
        
        // If we just updated to "Under review" and the review status is "In Review",
        // automatically open the review dialog
        if (justUpdatedToUnderReview && audit.review_status === 'In Review') {
          console.log('Automatically opening review dialog after status update');
          this.openReviewDialog(audit);
        }
        
      } catch (error) {
        console.error('Error updating review status:', error);
        // Revert the status change on error
        this.fetchReviewTasks(); // Reload data from server
        this.$popup.error(error.response?.data?.error || 'Failed to update review status. Please try again.');
        await this.sendPushNotification({
          title: 'Review Status Update Failed',
          message: `Failed to update review status for audit ID ${audit.audit_id}. Error: ${error.response?.data?.error || error.message}`,
          category: 'review',
          priority: 'high',
          user_id: 'default_user'
        });
      }
    },
    // --- Push Notification Method ---
    async sendPushNotification(notificationData) {
      try {
        const response = await fetch(API_ENDPOINTS.PUSH_NOTIFICATION, {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
          },
          body: JSON.stringify(notificationData)
        });
        if (response.ok) {
          console.log('Push notification sent successfully');
        } else {
          console.error('Failed to send push notification');
        }
      } catch (error) {
        console.error('Error sending push notification:', error);
      }
    },
    
    // Navigation methods
    navigateToAudit(row) {
      // Navigate to regular audit view
      this.$router.push(`/reviewer/task/${row.audit_id}`);
    },
    
    navigateToAIAuditUpload(row) {
      // Navigate to AI audit document upload page
      this.$router.push(`/auditor/ai-audit/${row.audit_id}/upload`);
    },
    
    isAIAudit(row) {
      // Check if this is an AI audit (you can modify this logic based on your data structure)
      // For now, we'll check if the audit type is 'A' or if it's specifically marked as AI
      return row.audit_type === 'A' || row.type === 'AI' || row.framework?.toLowerCase().includes('ai');
    },
  }
};
</script>

<style scoped>
@import '../styles/theme.css';
@import './Reviewer.css';

/* Additional styles for text wrapping and business unit column */
.cell-content-wrapper {
  word-wrap: break-word;
  word-break: break-word;
  overflow-wrap: break-word;
  hyphens: auto;
  max-width: 100%;
  white-space: normal;
  line-height: 1.4;
}

/* Ensure table cells have proper text wrapping */
:deep(.dynamic-table td) {
  word-wrap: break-word;
  word-break: break-word;
  overflow-wrap: break-word;
  hyphens: auto;
  white-space: normal;
  max-width: 200px;
  min-width: 120px;
}

:deep(.dynamic-table th) {
  word-wrap: break-word;
  word-break: break-word;
  overflow-wrap: break-word;
  hyphens: auto;
  white-space: normal;
  max-width: 200px;
  min-width: 120px;
}

/* Business unit specific styling */
:deep(.dynamic-table td[data-column="business_unit"]) {
  max-width: 150px;
  min-width: 120px;
}

/* Action buttons styling */
.btn-action {
  background: #4f7cff;
  color: white;
  border: none;
  padding: 6px 12px;
  border-radius: 4px;
  cursor: pointer;
  font-size: 0.85rem;
  margin-right: 8px;
  margin-bottom: 4px;
  transition: background-color 0.2s;
}

.btn-action:hover {
  background: #3b5bcc;
}

.btn-action.btn-ai {
  background: #8b5cf6;
}

.btn-action.btn-ai:hover {
  background: #7c3aed;
}

.btn-action i {
  margin-right: 4px;
}

/* Responsive adjustments for better text display */
@media screen and (max-width: 1400px) {
  :deep(.dynamic-table td),
  :deep(.dynamic-table th) {
    max-width: 180px;
    min-width: 100px;
    font-size: 0.9rem;
  }
}

@media screen and (max-width: 1200px) {
  :deep(.dynamic-table td),
  :deep(.dynamic-table th) {
    max-width: 160px;
    min-width: 90px;
    font-size: 0.85rem;
  }
}
</style>