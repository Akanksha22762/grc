<template>
  <div class="framework-explorer-container">
    <div class="export-controls">
      <div class="export-controls-inner">
        <select v-model="selectedExportFormat" class="export-dropdown">
          <option value="" disabled>Select format</option>
          <option value="xlsx">Excel (.xlsx)</option>
          <option value="pdf">PDF (.pdf)</option>
          <option value="csv">CSV (.csv)</option>
          <option value="json">JSON (.json)</option>
          <option value="xml">XML (.xml)</option>
          <option value="txt">Text (.txt)</option>
        </select>
        <button @click="exportFrameworkPolicies">
          Export
        </button>
      </div>
    </div>
    <div class="page-header">
      <h1>Framework Explorer</h1>
      <div class="page-header-underline"></div>
    </div>
    <div class="summary-cards">
      <div class="summary-card active-framework" @click="filterByStatus('Active', 'framework')">
        <div class="summary-card-content">
          <div class="summary-icon-label">
            <div class="summary-icon-wrapper">
              <i class="fas fa-shield-alt"></i>
            </div>
            <div class="summary-label">Active Framework</div>
          </div>
          <span class="summary-value">{{ summary.active_frameworks }}</span>
        </div>
      </div>
      <div class="summary-card inactive-framework" @click="filterByStatus('Inactive', 'framework')">
        <div class="summary-card-content">
          <div class="summary-icon-label">
            <div class="summary-icon-wrapper">
              <i class="fas fa-shield"></i>
            </div>
            <div class="summary-label">Inactive Framework</div>
          </div>
          <span class="summary-value">{{ summary.inactive_frameworks }}</span>
        </div>
      </div>
    </div>
    
    <!-- Framework Policy Counts Section - Show only when a framework is selected -->
    <div v-if="selectedFrameworkId && (selectedFrameworkPolicyCounts.active > 0 || selectedFrameworkPolicyCounts.inactive > 0)" class="framework-policy-summary-section">
      <h3 class="framework-policy-summary-title">
        {{ frameworks.find(fw => fw.id.toString() === selectedFrameworkId)?.name || 'Framework' }} Policy Counts
      </h3>
      <div class="framework-policy-summary-cards">
        <div class="summary-card active-policy">
          <div class="summary-card-content">
            <div class="summary-icon-label">
              <div class="summary-icon-wrapper">
                <i class="fas fa-file-circle-check"></i>
              </div>
              <div class="summary-label">Active Policies</div>
            </div>
            <span class="summary-value">{{ selectedFrameworkPolicyCounts.active || 0 }}</span>
          </div>
        </div>
        <div class="summary-card inactive-policy">
          <div class="summary-card-content">
            <div class="summary-icon-label">
              <div class="summary-icon-wrapper">
                <i class="fas fa-file-circle-xmark"></i>
              </div>
              <div class="summary-label">Inactive Policies</div>
            </div>
            <span class="summary-value">{{ selectedFrameworkPolicyCounts.inactive || 0 }}</span>
          </div>
        </div>
      </div>
    </div>
    
    <div class="top-controls">
      <div class="framework-dropdown-section">
        <CustomDropdown
          :config="frameworkDropdownConfig"
          v-model="selectedFrameworkId"
        />
      </div>
      <div class="internal-external-dropdown-section">
        <CustomDropdown
          :config="typeDropdownConfig"
          v-model="selectedInternalExternal"
        />
      </div>
      <div class="entity-dropdown-section">
        <CustomDropdown
          :config="entityDropdownConfig"
          v-model="selectedEntity"
        />
      </div>
      <div v-if="activeFilter" class="active-filter">
        <span>Filtered by: {{ activeFilter }}</span>
        <button class="clear-filter-btn" @click="clearFilter">Clear Filter</button>
      </div>
      
      <!-- View Toggle Controls -->
      <div class="view-toggle-controls">
        <button 
          class="view-toggle-btn" 
          :class="{ active: currentView === 'list' }"
          @click="currentView = 'list'"
          title="List View"
        >
          <i class="fas fa-list"></i>
        </button>
        <button 
          class="view-toggle-btn" 
          :class="{ active: currentView === 'card' }"
          @click="currentView = 'card'"
          title="Card View"
        >
          <i class="fas fa-th-large"></i>
        </button>
      </div>
    </div>

    <!-- List View -->
    <div v-if="currentView === 'list'" class="framework-list-container">
      <div class="framework-list-header">
        <div class="list-header-item framework-name">Framework</div>
        <div class="list-header-item framework-category">Category</div>
        <div class="list-header-item framework-type">Type</div>
        <div class="list-header-item framework-description">Description</div>
        <div class="list-header-item framework-status">Status</div>
        <div class="list-header-item framework-actions">Actions</div>
      </div>
      
      <div class="framework-list">
        <div v-for="fw in filteredFrameworks" :key="fw.id" class="framework-list-item" @click="goToPolicies(fw.id)">
          <div class="list-item-content">
            <div class="framework-name-cell">
              <div class="framework-icon">
                <i class="fas fa-book"></i>
              </div>
              <div class="framework-name-text">
                <div class="framework-title">{{ fw.name }}</div>
                <div class="framework-id">ID: {{ fw.id }}</div>
              </div>
            </div>
            
            <div class="framework-category-cell">
              <span class="category-badge">{{ fw.category }}</span>
            </div>
            
            <div class="framework-type-cell">
              <span class="type-badge" :class="{ 
                'type-internal': (fw.internalExternal || 'Internal') === 'Internal',
                'type-external': (fw.internalExternal || 'Internal') === 'External'
              }">
                {{ fw.internalExternal || 'Internal' }}
              </span>
            </div>
            
            <div class="framework-description-cell">
              <p class="description-text">{{ fw.description }}</p>
            </div>
            
            <div class="framework-status-cell">
              <div class="status-controls">
                <label class="switch" @click.stop>
                  <input type="checkbox" :checked="fw.status === 'Active'" @change.stop="toggleStatus(fw)" />
                  <span class="slider"></span>
                </label>
                <span class="switch-label" :class="fw.status === 'Active' ? 'active' : 'inactive'">{{ fw.status }}</span>
              </div>
            </div>
            
            <div class="framework-actions-cell">
              <button class="action-btn details-btn" @click.stop="showFrameworkDetails(fw.id)">
                <i class="fas fa-file-alt"></i>
                <span>Details</span>
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Card View -->
    <div v-if="currentView === 'card'" class="framework-cards-container">
      <div class="framework-cards-grid">
        <div v-for="fw in filteredFrameworks" :key="fw.id" class="framework-card" @click="goToPolicies(fw.id)">
          <div class="framework-card-header">
            <div class="framework-card-icon">
              <i class="fas fa-book"></i>
            </div>
            <div class="framework-card-status">
              <label class="switch" @click.stop>
                <input type="checkbox" :checked="fw.status === 'Active'" @change.stop="toggleStatus(fw)" />
                <span class="slider"></span>
              </label>
            </div>
          </div>
          
          <div class="framework-card-content">
            <h3 class="framework-card-title">{{ fw.name }}</h3>
            <p class="framework-card-id">ID: {{ fw.id }}</p>
            
            <div class="framework-card-badges">
              <span class="category-badge">{{ fw.category }}</span>
              <span class="type-badge" :class="{ 
                'type-internal': (fw.internalExternal || 'Internal') === 'Internal',
                'type-external': (fw.internalExternal || 'Internal') === 'External'
              }">
                {{ fw.internalExternal || 'Internal' }}
              </span>
            </div>
            
            <p class="framework-card-description">{{ fw.description }}</p>
            
            <div class="framework-card-footer">
              <span class="status-indicator" :class="fw.status === 'Active' ? 'active' : 'inactive'">
                {{ fw.status }}
              </span>
              <button class="card-details-btn" @click.stop="showFrameworkDetails(fw.id)">
                <i class="fas fa-info-circle"></i>
                Details
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
    
    <!-- Framework Details Modal -->
    <div v-if="showModal" class="modal-overlay" @click="closeModal">
      <div class="modal-content simple-modal" @click.stop>
        <button class="modal-close-btn simple-close" @click="closeModal">&times;</button>
        <div class="simple-modal-header">
          <h2>Framework Details</h2>
        </div>
        <div v-if="isLoadingDetails" class="modal-loading">
          <i class="fas fa-spinner fa-spin"></i> Loading details...
        </div>
        <div v-else-if="frameworkDetails" class="modal-body simple-modal-body">
          <div class="framework-details simple-framework-details">
            <div class="detail-row simple-detail-row">
              <span class="detail-label simple-detail-label">Framework Name</span>
              <span class="detail-value simple-detail-value">{{ frameworkDetails.FrameworkName }}</span>
            </div>
            <div class="detail-row simple-detail-row">
              <span class="detail-label simple-detail-label">Description</span>
              <span class="detail-value simple-detail-value">{{ frameworkDetails.FrameworkDescription }}</span>
            </div>
            <div class="detail-row simple-detail-row">
              <span class="detail-label simple-detail-label">Category</span>
              <span class="detail-value simple-detail-value">{{ frameworkDetails.Category }}</span>
            </div>
            <div class="detail-row simple-detail-row">
              <span class="detail-label simple-detail-label">Version</span>
              <span class="detail-value simple-detail-value">{{ frameworkDetails.CurrentVersion }}</span>
            </div>
            <div class="detail-row simple-detail-row">
              <span class="detail-label simple-detail-label">Status</span>
              <span class="detail-value simple-detail-value">{{ frameworkDetails.Status }}</span>
            </div>
            <div class="detail-row simple-detail-row">
              <span class="detail-label simple-detail-label">Active/Inactive</span>
              <span class="detail-value simple-detail-value">{{ frameworkDetails.ActiveInactive }}</span>
            </div>
            <div class="detail-row simple-detail-row">
              <span class="detail-label simple-detail-label">Identifier</span>
              <span class="detail-value simple-detail-value">{{ frameworkDetails.Identifier }}</span>
            </div>
            <div class="detail-row simple-detail-row">
              <span class="detail-label simple-detail-label">Effective Date</span>
              <span class="detail-value simple-detail-value">{{ formatDate(frameworkDetails.EffectiveDate) }}</span>
            </div>
            <div class="detail-row simple-detail-row">
              <span class="detail-label simple-detail-label">Start Date</span>
              <span class="detail-value simple-detail-value">{{ formatDate(frameworkDetails.StartDate) }}</span>
            </div>
            <div class="detail-row simple-detail-row">
              <span class="detail-label simple-detail-label">End Date</span>
              <span class="detail-value simple-detail-value">{{ formatDate(frameworkDetails.EndDate) }}</span>
            </div>
            <div class="detail-row simple-detail-row">
              <span class="detail-label simple-detail-label">Created By</span>
              <span class="detail-value simple-detail-value">{{ frameworkDetails.CreatedByName }}</span>
            </div>
            <div class="detail-row simple-detail-row">
              <span class="detail-label simple-detail-label">Created Date</span>
              <span class="detail-value simple-detail-value">{{ formatDate(frameworkDetails.CreatedByDate) }}</span>
            </div>
            <div class="detail-row simple-detail-row" v-if="frameworkDetails.DocURL">
              <span class="detail-label simple-detail-label">Documentation</span>
              <a :href="frameworkDetails.DocURL" target="_blank" class="doc-link simple-detail-value">View Documentation</a>
            </div>
          </div>
        </div>
        <div v-else class="modal-error">
          Failed to load framework details.
        </div>
      </div>
    </div>

    <!-- Popup Modal -->
    <PopupModal />
  </div>
</template>
 
<script setup>
import { ref, computed, onMounted, watch } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import axios from 'axios'
import { PopupService } from '@/modules/popus/popupService'
import PopupModal from '@/modules/popus/PopupModal.vue'
import CustomDropdown from '@/components/CustomDropdown.vue'
import { API_ENDPOINTS } from '@/config/api.js'

// Add view state
const currentView = ref('list') // 'list' or 'card'
 
const frameworks = ref([])
const selectedFrameworkId = ref('')
const selectedInternalExternal = ref('')
const selectedEntity = ref('')
const entities = ref([])
const router = useRouter()
const summary = ref({
  active_frameworks: 0,
  inactive_frameworks: 0,
  active_policies: 0,
  inactive_policies: 0
})
const isLoading = ref(false)
const statusFilter = ref(null)
const typeFilter = ref(null)
const selectedFrameworkPolicyCounts = ref({
  active: 0,
  inactive: 0
})
const activeFilter = computed(() => {
  const filters = []
  
  if (statusFilter.value && typeFilter.value) {
    filters.push(`${statusFilter.value} ${typeFilter.value}s`)
  }
  
  if (selectedInternalExternal.value) {
    filters.push(selectedInternalExternal.value)
  }
  
  if (selectedEntity.value) {
    const entityName = entities.value.find(e => e.id === selectedEntity.value)?.label || selectedEntity.value
    filters.push(entityName)
  }
  
  return filters.length > 0 ? filters.join(' & ') : null
})
 
// Modal and details states
const showModal = ref(false)
const isLoadingDetails = ref(false)
const frameworkDetails = ref(null)
 
// Add export controls above the framework grid
const selectedExportFormat = ref('');

// Add push notification function
const sendPushNotification = async (notificationData) => {
  try {
    // Get JWT token from localStorage
    const token = localStorage.getItem('access_token');
    const headers = {
      'Content-Type': 'application/json',
    };
    
    // Add Authorization header if token exists
    if (token) {
      headers['Authorization'] = `Bearer ${token}`;
    }
    
    const response = await fetch(API_ENDPOINTS.PUSH_NOTIFICATION, {
      method: 'POST',
      headers: headers,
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
};

const exportFrameworkPolicies = async () => {
  if (!selectedExportFormat.value) {
    PopupService.warning('Please select a format.', 'Missing Selection');
    return;
  }
  try {
    // Call the new export-all endpoint
    const res = await axios.post(API_ENDPOINTS.FRAMEWORKS_EXPORT_ALL, {
      format: selectedExportFormat.value
    });
    const { file_url, file_name } = res.data;
    if (!file_url || !file_name) {
      PopupService.error('Export failed: No file URL or name returned.', 'Export Error');
      sendPushNotification({
        title: 'Framework Export Failed',
        message: 'Export failed: No file URL or name returned.',
        category: 'framework',
        priority: 'high',
        user_id: 'default_user'
      });
      return;
    }
    
    // Automatically open the AWS URL in a new tab
    try {
      // Open the file URL in a new tab
      window.open(file_url, '_blank');
      
      PopupService.success('Export completed successfully! File opened in new tab.', 'Export Success');
      sendPushNotification({
        title: 'Framework Export Completed',
        message: `Framework export completed successfully in ${selectedExportFormat.value.toUpperCase()} format (ALL frameworks). File opened in new tab.`,
        category: 'framework',
        priority: 'medium',
        user_id: 'default_user'
      });
    } catch (openErr) {
      // Fallback: if opening in new tab fails, try to download the file
      console.warn('Failed to open file in new tab, falling back to download:', openErr);
      try {
        const fileRes = await axios.get(file_url, { responseType: 'blob' });
        const url = window.URL.createObjectURL(new Blob([fileRes.data]));
        const link = document.createElement('a');
        link.href = url;
        link.setAttribute('download', file_name);
        document.body.appendChild(link);
        link.click();
        link.remove();
        window.URL.revokeObjectURL(url);
        
        PopupService.success('Export completed successfully! File downloaded.', 'Export Success');
        sendPushNotification({
          title: 'Framework Export Completed',
          message: `Framework export completed successfully in ${selectedExportFormat.value.toUpperCase()} format (ALL frameworks). File downloaded.`,
          category: 'framework',
          priority: 'medium',
          user_id: 'default_user'
        });
      } catch (downloadErr) {
        PopupService.success('Export completed successfully! File available at AWS URL.', 'Export Success');
        sendPushNotification({
          title: 'Framework Export Completed',
          message: `Framework export completed successfully in ${selectedExportFormat.value.toUpperCase()} format (ALL frameworks). File available at AWS URL.`,
          category: 'framework',
          priority: 'medium',
          user_id: 'default_user'
        });
        console.error('Download fallback also failed:', downloadErr);
      }
    }
  } catch (err) {
    PopupService.error('Export failed. Please try again.', 'Export Error');
    sendPushNotification({
      title: 'Framework Export Failed',
      message: `Failed to export frameworks: ${err.response?.data?.error || err.message}`,
      category: 'framework',
      priority: 'high',
      user_id: 'default_user'
    });
    console.error(err);
  }
};
 
// Format date for display
const formatDate = (dateString) => {
  if (!dateString) return 'N/A'
  try {
    const date = new Date(dateString)
    return date.toLocaleDateString()
  } catch (e) {
    return dateString
  }
}
 
// Fetch frameworks from API
const fetchFrameworks = async () => {
  isLoading.value = true
  try {
    const params = {}
    if (selectedEntity.value) {
      params.entity = selectedEntity.value
    }
    
    const response = await axios.get(API_ENDPOINTS.FRAMEWORK_EXPLORER, { params })
    frameworks.value = response.data.frameworks
    summary.value = response.data.summary
  } catch (error) {
    console.error('Error fetching frameworks:', error)
  } finally {
    isLoading.value = false
  }
}

// Fetch entities from API
const fetchEntities = async () => {
  try {
    const response = await axios.get(API_ENDPOINTS.ENTITIES)
    entities.value = response.data.entities || []
  } catch (error) {
    console.error('Error fetching entities:', error)
  }
}
 
// Show framework details
const showFrameworkDetails = async (frameworkId) => {
  frameworkDetails.value = null
  showModal.value = true
  isLoadingDetails.value = true
 
  try {
    const response = await axios.get(API_ENDPOINTS.FRAMEWORK_DETAILS(frameworkId))
    frameworkDetails.value = response.data
  } catch (error) {
    console.error('Error fetching framework details:', error)
  } finally {
    isLoadingDetails.value = false
  }
}
 
// Close the modal
const closeModal = () => {
  showModal.value = false
}
 
// Filter frameworks by status
const filterByStatus = (status, type) => {
  // Check if we're clicking the same filter that's already active
  if (statusFilter.value === status && typeFilter.value === type) {
    // Clear the filter if it's already active
    clearFilter();
  } else {
    // Apply the new filter
    statusFilter.value = status;
    typeFilter.value = type;
  }
}
 
// Clear all filters
const clearFilter = () => {
  statusFilter.value = null
  typeFilter.value = null
  selectedInternalExternal.value = ''
  selectedEntity.value = ''
}
 
// Toggle framework status
const toggleStatus = async (fw) => {
  try {
    // Check if we're deactivating (Active -> Inactive)
    if (fw.status === 'Active') {
      // First fetch the list of available reviewers
      try {
        const reviewersResponse = await axios.get(API_ENDPOINTS.USERS_FOR_REVIEWER_SELECTION);
        const reviewers = reviewersResponse.data;
        
        if (reviewers.length === 0) {
          PopupService.warning('No reviewers available. Please contact an administrator.', 'No Reviewers');
          // Send push notification for no reviewers available
          sendPushNotification({
            title: 'No Reviewers Available',
            message: 'No reviewers available for framework deactivation. Please contact an administrator.',
            category: 'framework',
            priority: 'medium',
            user_id: 'default_user'
          });
          return;
        }
        
        // Create reviewer selection popup
        const reviewerOptions = reviewers.map(reviewer => ({
          value: reviewer.UserId,
          label: `${reviewer.UserName} (${reviewer.Email})`
        }));
        
        // Use popup service for reviewer selection and reason input
        PopupService.select(
          'Please select a reviewer for this framework deactivation request:',
          'Select Reviewer',
          reviewerOptions,
          async (selectedReviewerId) => {
            console.log('DEBUG: Selected reviewer ID:', selectedReviewerId, 'Type:', typeof selectedReviewerId);
            if (!selectedReviewerId) {
              PopupService.warning('Reviewer selection is required.', 'Missing Information');
              // Send push notification for missing reviewer selection
              sendPushNotification({
                title: 'Reviewer Selection Required',
                message: 'Reviewer selection is required for framework deactivation.',
                category: 'framework',
                priority: 'medium',
                user_id: 'default_user'
              });
              return;
            }
            
            // Now ask for the reason
            PopupService.comment(
              'Please provide a reason for deactivating this framework:',
              'Framework Deactivation',
              async (reason) => {
                console.log('DEBUG: Reason provided:', reason);
                if (!reason || reason.trim() === '') {
                  PopupService.warning('Deactivation reason is required.', 'Missing Information');
                  // Send push notification for missing reason
                  sendPushNotification({
                    title: 'Deactivation Reason Required',
                    message: 'Deactivation reason is required for framework deactivation.',
                    category: 'framework',
                    priority: 'medium',
                    user_id: 'default_user'
                  });
                  return;
                }
                
                try {
                  console.log('DEBUG: Sending API request with data:', {
                    reason: reason.trim(),
                    cascadeToApproved: true,
                    ReviewerId: selectedReviewerId,
                    UserId: 1
                  });
                  
                  // Call the API to request status change approval
                  const response = await axios.post(API_ENDPOINTS.FRAMEWORK_REQUEST_STATUS_CHANGE(fw.id), {
                    reason: reason.trim(),
                    cascadeToApproved: true,
                    ReviewerId: selectedReviewerId,
                    UserId: 1 // You might want to get this from user context
                  });
                  
                  console.log('DEBUG: API response:', response.data);
                  
                  // Show success message
                  PopupService.success('Framework deactivation request submitted. Awaiting approval.', 'Request Submitted');
                  
                  // Send push notification for successful deactivation request
                  sendPushNotification({
                    title: 'Framework Deactivation Request Submitted',
                    message: `Framework "${fw.name}" deactivation request submitted successfully. Awaiting approval.`,
                    category: 'framework',
                    priority: 'high',
                    user_id: 'default_user'
                  });
                  
                  // Refresh data to reflect the new 'Under Review' status
                  await fetchFrameworks();
                } catch (error) {
                  console.error('Error submitting deactivation request:', error);
                  console.error('Error response:', error.response?.data);
                  PopupService.error('Failed to submit deactivation request. Please try again.', 'Request Failed');
                  
                  // Send push notification for deactivation request failure
                  sendPushNotification({
                    title: 'Framework Deactivation Request Failed',
                    message: `Failed to submit deactivation request for framework "${fw.name}": ${error.response?.data?.error || error.message}`,
                    category: 'framework',
                    priority: 'high',
                    user_id: 'default_user'
                  });
                }
              }
            );
          }
        );
        
      } catch (error) {
        console.error('Error fetching reviewers:', error);
        PopupService.error('Failed to fetch reviewers. Please try again.', 'Error');
        
        // Send push notification for reviewer fetch failure
        sendPushNotification({
          title: 'Failed to Fetch Reviewers',
          message: `Failed to fetch reviewers for framework deactivation: ${error.response?.data?.error || error.message}`,
          category: 'framework',
          priority: 'high',
          user_id: 'default_user'
        });
        return;
      }
    } else {
      // For activation (Inactive -> Active), use the direct toggle endpoint
      const response = await axios.post(API_ENDPOINTS.FRAMEWORK_TOGGLE_STATUS(fw.id), {
        reason: 'Reactivating framework',
        cascadeToApproved: true
      });
     
      // Update local state
      fw.status = response.data.status || 'Active';
     
      // Show feedback to the user
      let message = `Framework status change request submitted.`;
     
      PopupService.success(message, 'Status Update');
      
      // Send push notification for successful activation
      sendPushNotification({
        title: 'Framework Activation Successful',
        message: `Framework "${fw.name}" has been successfully activated.`,
        category: 'framework',
        priority: 'high',
        user_id: 'default_user'
      });
     
      // Refresh summary counts
      await fetchFrameworks();
    }
  } catch (error) {
    console.error('Error toggling framework status:', error);
    PopupService.error('Failed to update framework status. Please try again.', 'Update Failed');
    
    // Send push notification for status toggle failure
    sendPushNotification({
      title: 'Framework Status Update Failed',
      message: `Failed to update framework "${fw.name}" status: ${error.response?.data?.error || error.message}`,
      category: 'framework',
      priority: 'high',
      user_id: 'default_user'
    });
  }
}
 
const filteredFrameworks = computed(() => {
  let result = frameworks.value;
 
  // Apply framework ID filter if selected
  if (selectedFrameworkId.value) {
    console.log('Filtering frameworks by ID:', selectedFrameworkId.value);
    result = result.filter(fw => fw.id === parseInt(selectedFrameworkId.value));
    // Make sure to fetch policy counts if not already fetched
    if (selectedFrameworkPolicyCounts.value.active === 0 && selectedFrameworkPolicyCounts.value.inactive === 0) {
      console.log('Fetching policy counts from filteredFrameworks');
      fetchFrameworkPolicyCounts(selectedFrameworkId.value);
    }
    return result;
  }
 
  // Apply Internal/External filter
  if (selectedInternalExternal.value) {
    result = result.filter(fw => fw.internalExternal === selectedInternalExternal.value);
  }

  // Entity filtering is handled by the backend API
  // The frameworks data is already filtered when selectedEntity changes
 
  // Apply status and type filters
  if (statusFilter.value && typeFilter.value) {
    if (typeFilter.value === 'framework') {
      // Filter frameworks by their status
      result = result.filter(fw => fw.status === statusFilter.value);
    } else if (typeFilter.value === 'policy') {
      // Filter frameworks that have active/inactive policies
      if (statusFilter.value === 'Active') {
        result = result.filter(fw => fw.active_policies_count > 0);
      } else {
        result = result.filter(fw => fw.inactive_policies_count > 0);
      }
    }
  }
 
  return result;
})
 
function goToPolicies(frameworkId) {
  // Set the selected framework ID to trigger the watch function
  selectedFrameworkId.value = frameworkId.toString();
  
  // Fetch policy counts before navigating
  fetchFrameworkPolicyCounts(frameworkId);
  
  // Store the policy counts in localStorage for use in the policies view
  localStorage.setItem('framework_active_policies', selectedFrameworkPolicyCounts.value.active || 0);
  localStorage.setItem('framework_inactive_policies', selectedFrameworkPolicyCounts.value.inactive || 0);
  localStorage.setItem('framework_name', frameworks.value.find(fw => fw.id === parseInt(frameworkId))?.name || '');
  
  const routeParams = { name: 'FrameworkPolicies', params: { frameworkId } }
  
  // If an entity filter is selected, pass it as a query parameter
  if (selectedEntity.value) {
    routeParams.query = { entity: selectedEntity.value }
  }
  
  router.push(routeParams)
}
 
// Watch for entity filter changes
watch(selectedEntity, () => {
  fetchFrameworks()
})

// Watch for changes to selectedFrameworkId and fetch policy counts
watch(selectedFrameworkId, async (newVal) => {
  console.log('selectedFrameworkId changed:', newVal);
  if (newVal) {
    console.log('Fetching policy counts for framework:', newVal);
    await fetchFrameworkPolicyCounts(newVal);
  } else {
    console.log('No framework selected, resetting policy counts');
    // Reset counts when no framework is selected
    selectedFrameworkPolicyCounts.value = {
      active: 0,
      inactive: 0
    };
  }
});

// Fetch policy counts for a specific framework
const fetchFrameworkPolicyCounts = async (frameworkId) => {
  try {
    const response = await axios.get(API_ENDPOINTS.FRAMEWORK_POLICY_COUNTS(frameworkId));
    console.log('Framework policy counts:', response.data);
    selectedFrameworkPolicyCounts.value = {
      active: response.data.active_policies || 0,
      inactive: response.data.inactive_policies || 0
    };
  } catch (error) {
    console.error('Error fetching framework policy counts:', error);
    selectedFrameworkPolicyCounts.value = {
      active: 0,
      inactive: 0
    };
  }
};

// Fetch frameworks on component mount
onMounted(() => {
  fetchEntities()
  
  // Check if there's an entity filter from the route query parameters
  const entityFromRoute = useRoute().query.entity
  if (entityFromRoute) {
    selectedEntity.value = entityFromRoute
  }
  
  fetchFrameworks() // Fetch frameworks after setting entity filter
})

// Dropdown configs
const frameworkDropdownConfig = computed(() => ({
  label: 'Framework',
  values: [
    { value: '', label: 'Select Framework' },
    ...frameworks.value.map(fw => ({ value: String(fw.id), label: fw.name }))
  ]
}))
const typeDropdownConfig = {
  label: 'Type',
  values: [
    { value: '', label: 'All Types' },
    { value: 'Internal', label: 'Internal' },
    { value: 'External', label: 'External' }
  ]
}
const entityDropdownConfig = computed(() => ({
  label: 'Entity',
  values: [
    { value: '', label: 'All Entities' },
    ...entities.value.map(entity => ({ value: String(entity.id), label: entity.label }))
  ]
}))
</script>
 
<style scoped>
.framework-explorer-container {
  padding: 24px 32px;
  margin-left: 280px;
  width: calc(100vw - 280px - 64px);
  box-sizing: border-box;
  position: relative;
  padding-top: 10px; /* Add space for export controls */
}
.page-header {
  margin-bottom: 18px;
  margin-top: 0;
}
.page-header h1 {
  font-size: 2rem;
  font-weight: 700;
  color: #2c3e50;
  margin: 0 0 8px 0;
  letter-spacing: -1px;
}
.page-header-underline {
  width: 75px;
  height: 5px;
  border-radius: 3px;
  background: linear-gradient(90deg, #3b82f6 0%, #6366f1 100%);
  margin-top: 0;
}
.export-controls {
  position: absolute;
  top: 20px;
  right: 32px;
  z-index: 10;
  display: flex;
  justify-content: flex-end;
  align-items: center;
  width: auto;
  margin-bottom: 0;
}
.export-controls-inner {
  display: flex;
  gap: 8px;
  align-items: center;
}
.export-dropdown {
  min-width: 120px;
  height: 32px;
  border-radius: 8px;
  border: 1.5px solid #e2e8f0;
  font-size: 0.85rem;
  padding: 0 10px;
  background: #fff;
  color: #222;
}
.export-controls button {
  padding: 6px 16px;
  border-radius: 8px;
  border: none;
  font-size: 0.85rem;
  font-weight: 600;
  cursor: pointer;
  background: #4f6cff;
  color: #fff;
  transition: background 0.2s;
}
.export-controls button:disabled {
  background: #bfc8e6;
  cursor: not-allowed;
}
.summary-cards {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 8px; /* reduce gap */
  margin-bottom: 24px;
  flex-wrap: wrap; /* allow wrapping */
  width: 100%;
}
.summary-card {
  display: flex;
  flex-direction: row;
  align-items: center;
  justify-content: space-between;
  background: #f2f2f7;
  border-radius: 16px;
  padding: 10px 8px;
  font-size: 0.8rem;
  font-weight: 600;
  text-align: center;
  min-width: 0;
  max-width: 170px; /* reduce max-width */
  min-height: 80px;
  box-shadow: 0 2px 12px rgba(79,108,255,0.10);
  transition: box-shadow 0.18s, transform 0.18s;
  position: relative;
  cursor: pointer;
  flex: 1 1 0;
  margin: 4px;
}
.summary-card.active-framework {
  background: linear-gradient(135deg, #e8f7ee 60%, #f2f2f7 100%);
}
.summary-card.inactive-framework {
  background: linear-gradient(135deg, #fbeaea 60%, #f2f2f7 100%);
}
.summary-card.active-policy {
  background: linear-gradient(135deg, #e6f7ff 60%, #f2f2f7 100%);
}
.summary-card.inactive-policy {
  background: linear-gradient(135deg, #fffbe6 60%, #f2f2f7 100%);
}
.summary-card-content {
  display: flex;
  flex-direction: row;
  align-items: center;
  justify-content: space-between;
  width: 100%;
  height: 100%;
}
.summary-icon-label {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-bottom: 0;
}
.summary-label {
  font-size: 1rem;
  font-weight: 600;
  color: #222;
}
.summary-value {
  display: block;
  font-size: 1.2rem;
  font-weight: 700;
  margin-top: 0;
  color: #222;
  margin-left: 18px;
}
.summary-icon-wrapper {
  width: 44px;
  height: 44px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 10px;
  font-size: 1.4rem;
  transition: all 0.3s ease;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
}
.active-framework .summary-icon-wrapper {
  background: #e8f7ee;
  color: #22a722;
}
.inactive-framework .summary-icon-wrapper {
  background: #fbeaea;
  color: #e53935;
}
.active-policy .summary-icon-wrapper {
  background: #e6f7ff;
  color: #4f6cff;
}
.inactive-policy .summary-icon-wrapper {
  background: #fff5e6;
  color: #f5a623;
}
.summary-card:hover .summary-icon-wrapper {
  transform: scale(1.1);
  box-shadow: 0 6px 16px rgba(0, 0, 0, 0.08);
}
.summary-card:hover {
  transform: translateY(-3px);
  box-shadow: 0 8px 20px rgba(79,108,255,0.15);
}
.summary-value {
  display: block;
  font-size: 1.2rem;
  font-weight: 700;
  margin-top: 0;
  color: #222;
}
.top-controls {
  display: flex;
  align-items: center;
  justify-content: flex-start;
  gap: 20px;
  margin-bottom: 5px;
  width: 100%;
  flex-wrap: wrap;
  max-width: 100%;
}
.framework-dropdown-section,
.internal-external-dropdown-section,
.entity-dropdown-section {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-bottom: 0;
}
.framework-dropdown,
.internal-external-dropdown,
.entity-dropdown {
  min-width: 140px;
  height: 32px;
  border-radius: 8px;
  border: 1.5px solid #e2e8f0;
  font-size: 0.85rem;
  padding: 0 10px;
  background: white;
  cursor: pointer;
  transition: border-color 0.2s ease;
}
.framework-dropdown:hover,
.internal-external-dropdown:hover,
.entity-dropdown:hover {
  border-color: #4f6cff;
}
.framework-dropdown:focus,
.internal-external-dropdown:focus,
.entity-dropdown:focus {
  outline: none;
  border-color: #4f6cff;
  box-shadow: 0 0 0 3px rgba(79, 108, 255, 0.1);
}
.active-filter {
  display: flex;
  align-items: center;
  gap: 10px;
  background: #f0f4ff;
  padding: 6px 12px;
  border-radius: 8px;
  font-size: 0.85rem;
  color: #4f6cff;
}
.clear-filter-btn {
  background: #4f6cff;
  color: white;
  border: none;
  border-radius: 6px;
  padding: 4px 8px;
  font-size: 0.75rem;
  cursor: pointer;
  transition: background 0.2s;
}
.clear-filter-btn:hover {
  background: #d0d0d0;
}

/* View Toggle Controls */
.view-toggle-controls {
  display: flex;
  align-items: center;
  gap: 4px;
  background: #f8faff;
  border-radius: 8px;
  padding: 4px;
  border: 1px solid #e8edfa;
  margin-left: auto;
}

.view-toggle-btn {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 36px;
  height: 32px;
  border: none;
  border-radius: 6px;
  background: transparent;
  color: #64748b;
  cursor: pointer;
  transition: all 0.2s ease;
  font-size: 0.9rem;
}

.view-toggle-btn:hover {
  background: #e8edfa;
  color: #4f6cff;
}

.view-toggle-btn.active {
  background: #4f6cff;
  color: white;
  box-shadow: 0 2px 4px rgba(79, 108, 255, 0.2);
}

.framework-policy-summary-section {
  background: #f8faff;
  border-radius: 16px;
  padding: 20px;
  margin-bottom: 24px;
  box-shadow: 0 2px 10px rgba(79, 108, 255, 0.08);
  border: 1px solid #e8edfa;
}

.framework-policy-summary-title {
  font-size: 1.2rem;
  font-weight: 600;
  color: #2c3e50;
  margin: 0 0 15px 0;
  text-align: center;
}

.framework-policy-summary-cards {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 20px;
  margin-bottom: 0;
  flex-wrap: nowrap;
  width: 100%;
  max-width: 500px;
  margin: 0 auto;
}

.framework-policy-summary-cards .summary-card {
  flex: 1;
  min-width: 200px;
  max-width: 240px;
  cursor: default;
}

/* Framework List Styles */
.framework-list-container {
  width: 100%;
  margin-top: 20px;
  background: #fff;
  border-radius: 16px;
  overflow: hidden;
  box-shadow: 0 4px 20px rgba(79, 108, 255, 0.08);
  border: 1px solid #e8edfa;
}

.framework-list-header {
  display: grid;
  grid-template-columns: 2fr 1.2fr 1fr 2.5fr 1.2fr 1.2fr;
  gap: 20px;
  padding: 20px 24px;
  background: linear-gradient(135deg, #f8faff 0%, #f0f4ff 100%);
  border-bottom: 2px solid #e8edfa;
  font-weight: 700;
  font-size: 0.9rem;
  color: #2c3e50;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.list-header-item {
  display: flex;
  align-items: center;
  justify-content: flex-start;
}

.framework-list {
  background: #fff;
}

.framework-list-item {
  border-bottom: 1px solid #f1f5f9;
  transition: all 0.2s ease;
  cursor: pointer;
}

.framework-list-item:hover {
  background: linear-gradient(135deg, #f8faff 0%, #f0f4ff 100%);
  transform: translateX(4px);
  box-shadow: inset 4px 0 0 #4f6cff;
}

.framework-list-item:last-child {
  border-bottom: none;
}

.list-item-content {
  display: grid;
  grid-template-columns: 2fr 1.2fr 1fr 2.5fr 1.2fr 1.2fr;
  gap: 20px;
  padding: 20px 24px;
  align-items: center;
}

.framework-name-cell {
  display: flex;
  align-items: center;
  gap: 12px;
}

.framework-icon {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 40px;
  height: 40px;
  background: linear-gradient(135deg, #e8edfa 0%, #d0d9f7 100%);
  border-radius: 12px;
  color: #4f6cff;
  font-size: 1.1rem;
  flex-shrink: 0;
  box-shadow: 0 2px 8px rgba(79, 108, 255, 0.15);
}

.framework-name-text {
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.framework-title {
  font-size: 1.1rem;
  font-weight: 700;
  color: #2c3e50;
  line-height: 1.2;
}

.framework-id {
  font-size: 0.8rem;
  color: #64748b;
  font-weight: 500;
}

.framework-category-cell {
  display: flex;
  align-items: center;
}

.category-badge {
  background: linear-gradient(135deg, #e8edfa 0%, #d0d9f7 100%);
  color: #4f6cff;
  padding: 6px 12px;
  border-radius: 20px;
  font-size: 0.85rem;
  font-weight: 600;
  border: 1px solid #c7d0f0;
}

.framework-type-cell {
  display: flex;
  align-items: center;
}

.type-badge {
  padding: 6px 12px;
  border-radius: 20px;
  font-size: 0.85rem;
  font-weight: 600;
  text-transform: capitalize;
}

.type-badge.type-internal {
  background: linear-gradient(135deg, #d1fae5 0%, #a7f3d0 100%);
  color: #059669;
  border: 1px solid #6ee7b7;
}

.type-badge.type-external {
  background: linear-gradient(135deg, #fecaca 0%, #fca5a5 100%);
  color: #dc2626;
  border: 1px solid #f87171;
}

.framework-description-cell {
  display: flex;
  align-items: center;
}

.description-text {
  font-size: 0.9rem;
  color: #64748b;
  line-height: 1.4;
  margin: 0;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.framework-status-cell {
  display: flex;
  align-items: center;
  justify-content: center;
}

.status-controls {
  display: flex;
  align-items: center;
  gap: 8px;
}

.framework-actions-cell {
  display: flex;
  align-items: center;
  justify-content: center;
}

.action-btn {
  display: flex;
  align-items: center;
  gap: 6px;
  padding: 8px 16px;
  border: none;
  border-radius: 8px;
  font-size: 0.85rem;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
  text-decoration: none;
  background: linear-gradient(135deg, #f0f4ff 0%, #e0e7ff 100%);
  color: #4f6cff;
  border: 1px solid #c7d0f0;
}

.action-btn:hover {
  background: linear-gradient(135deg, #e0e7ff 0%, #c7d2fe 100%);
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(79, 108, 255, 0.2);
}

.action-btn i {
  font-size: 0.9rem;
}

/* Framework Cards Styles */
.framework-cards-container {
  width: 100%;
  margin-top: 20px;
}

.framework-cards-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
  gap: 24px;
  padding: 0;
}

.framework-card {
  background: #fff;
  border-radius: 16px;
  padding: 24px;
  box-shadow: 0 4px 20px rgba(79, 108, 255, 0.08);
  border: 1px solid #e8edfa;
  cursor: pointer;
  transition: all 0.3s ease;
  position: relative;
  overflow: hidden;
}

.framework-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 8px 32px rgba(79, 108, 255, 0.15);
  border-color: #4f6cff;
}

.framework-card-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 16px;
}

.framework-card-icon {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 48px;
  height: 48px;
  background: linear-gradient(135deg, #e8edfa 0%, #d0d9f7 100%);
  border-radius: 12px;
  color: #4f6cff;
  font-size: 1.3rem;
  box-shadow: 0 4px 12px rgba(79, 108, 255, 0.2);
}

.framework-card-status {
  display: flex;
  align-items: center;
}

.framework-card-content {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.framework-card-title {
  font-size: 1.25rem;
  font-weight: 700;
  color: #2c3e50;
  margin: 0;
  line-height: 1.3;
}

.framework-card-id {
  font-size: 0.85rem;
  color: #64748b;
  margin: 0;
  font-weight: 500;
}

.framework-card-badges {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
  margin: 8px 0;
}

.framework-card-description {
  font-size: 0.95rem;
  color: #64748b;
  line-height: 1.5;
  margin: 0;
  display: -webkit-box;
  -webkit-line-clamp: 3;
  -webkit-box-orient: vertical;
  overflow: hidden;
  flex-grow: 1;
}

.framework-card-footer {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-top: 16px;
  padding-top: 16px;
  border-top: 1px solid #f1f5f9;
}

.status-indicator {
  padding: 4px 12px;
  border-radius: 20px;
  font-size: 0.8rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.status-indicator.active {
  background: linear-gradient(135deg, #d1fae5 0%, #a7f3d0 100%);
  color: #059669;
  border: 1px solid #6ee7b7;
}

.status-indicator.inactive {
  background: linear-gradient(135deg, #fecaca 0%, #fca5a5 100%);
  color: #dc2626;
  border: 1px solid #f87171;
}

.card-details-btn {
  display: flex;
  align-items: center;
  gap: 6px;
  padding: 8px 16px;
  border: none;
  border-radius: 8px;
  font-size: 0.85rem;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
  background: linear-gradient(135deg, #f0f4ff 0%, #e0e7ff 100%);
  color: #4f6cff;
  border: 1px solid #c7d0f0;
}

.card-details-btn:hover {
  background: linear-gradient(135deg, #e0e7ff 0%, #c7d2fe 100%);
  transform: translateY(-1px);
  box-shadow: 0 2px 8px rgba(79, 108, 255, 0.2);
}

.switch {
  position: relative;
  display: inline-block;
  width: 44px;
  height: 26px;
  margin-right: 6px;
  vertical-align: middle;
}
.switch input {
  opacity: 0;
  width: 0;
  height: 0;
}
.slider {
  position: absolute;
  cursor: pointer;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background-color: #4f6cff;
  -webkit-transition: .4s;
  transition: .4s;
  border-radius: 26px;
}
.slider:before {
  position: absolute;
  content: "";
  height: 18px;
  width: 18px;
  left: 4px;
  bottom: 4px;
  background-color: #f5f6fa;
  -webkit-transition: .4s;
  transition: .4s;
  border-radius: 50%;
}
.switch input:checked + .slider {
  background-color: #4f6cff;
}
.switch input:not(:checked) + .slider {
  background-color: #bfc8e6;
}
.switch input:checked + .slider:before {
  -webkit-transform: translateX(18px);
  -ms-transform: translateX(18px);
  transform: translateX(18px);
}
.switch-label {
  font-weight: 600;
  color: #4f6cff;
  min-width: 50px;
  display: inline-block;
  text-align: left;
  font-size: 0.8rem;
}
.switch-label.active {
  color: #22a722;
}
.switch-label.inactive {
  color: #e53935;
}

/* Responsive Grid Adjustments */
@media (max-width: 1400px) {
  .framework-list-header,
  .list-item-content {
    grid-template-columns: 1.8fr 1fr 0.8fr 2fr 1fr 1fr;
    gap: 16px;
  }
  
  .framework-cards-grid {
    grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
    gap: 20px;
  }
}

@media (max-width: 1200px) {
  .framework-list-header,
  .list-item-content {
    grid-template-columns: 2fr 1fr 0.8fr 1.5fr 1fr 1fr;
    gap: 12px;
  }
  
  .framework-list-container {
    margin-left: -20px;
    margin-right: -20px;
    border-radius: 0;
  }
  
  .framework-cards-grid {
    grid-template-columns: repeat(auto-fill, minmax(260px, 1fr));
    gap: 16px;
  }
}

@media (max-width: 768px) {
  .framework-list-header {
    display: none;
  }
  
  .list-item-content {
    display: flex;
    flex-direction: column;
    gap: 12px;
    padding: 16px;
  }
  
  .framework-name-cell,
  .framework-category-cell,
  .framework-type-cell,
  .framework-description-cell,
  .framework-status-cell,
  .framework-actions-cell {
    width: 100%;
    justify-content: flex-start;
  }
  
  .framework-list-item:hover {
    transform: none;
    box-shadow: none;
  }
  
  .framework-cards-grid {
    grid-template-columns: 1fr;
    gap: 16px;
  }
  
  .view-toggle-controls {
    margin-left: 0;
    margin-top: 10px;
  }
  
  .top-controls {
    flex-direction: column;
    align-items: stretch;
    gap: 12px;
  }
}
 
/* Modal styles */
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background-color: rgba(0, 0, 0, 0.6);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 1000;
}
.modal-content {
  position: relative;
  background: white;
  border-radius: 12px;
  width: 90%;
  max-width: 700px;
  max-height: 85vh;
  overflow-y: auto;
  box-shadow: 0 5px 30px rgba(0, 0, 0, 0.15);
}
.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 20px 30px;
  border-bottom: 1px solid #eee;
}
.modal-header h3 {
  margin: 0;
  color: #2c3e50;
  font-size: 1.6rem;
  font-weight: 700;
}
.modal-close-btn {
  position: absolute;
  top: 15px;
  right: 20px;
  font-size: 2.2rem;
  font-weight: bold;
  color: #666;
  cursor: pointer;
  transition: color 0.2s;
  background: transparent;
  border: none;
  padding: 0;
  width: 40px;
  height: 40px;
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 10;
}
.modal-close-btn:hover {
  color: #e53935;
}
.modal-body {
  padding: 25px 30px;
}
.modal-loading, .modal-error {
  padding: 30px;
  text-align: center;
  color: #666;
  font-size: 1.1rem;
}
.detail-row {
  margin-bottom: 18px;
  display: flex;
  flex-wrap: wrap;
}
.detail-label {
  font-weight: 600;
  width: 160px;
  color: #444;
  font-size: 1rem;
  position: relative;
  padding-right: 12px;
}
.detail-label::after {
  content: ":";
  position: absolute;
  right: 4px;
}
.detail-value {
  flex: 1;
  min-width: 200px;
  font-size: 1rem;
  color: #2c3e50;
  font-weight: 500;
}
.doc-link {
  color: #4f6cff;
  text-decoration: none;
  font-weight: 600;
  display: inline-block;
  padding: 6px 12px;
  background: #f0f4ff;
  border-radius: 6px;
  transition: all 0.2s ease;
  font-size: 0.95rem;
}
.doc-link:hover {
  text-decoration: none;
  background: #e0e7ff;
  transform: translateY(-2px);
  box-shadow: 0 3px 8px rgba(79,108,255,0.15);
}
.framework-details {
  margin-top: 10px;
  background: #fcfcff;
  border-radius: 8px;
  padding: 15px;
}
.simple-modal {
  background: #fff !important;
  border-radius: 16px;
  box-shadow: 0 5px 30px rgba(0,0,0,0.10);
  padding: 28px 32px 24px 32px;
  max-width: 600px !important;
  width: 100%;
  position: relative;
  min-height: 500px !important;
  display: flex;
  flex-direction: column;
}
.simple-modal-header {
  margin-bottom: 32px;
  padding: 0;
}
.simple-modal-header h2 {
  font-size: 2.2rem;
  font-weight: 700;
  color: #222;
  margin: 0;
  text-align: left;
}
.simple-close {
  position: absolute;
  top: 24px;
  right: 32px;
  font-size: 2rem;
  color: #888;
  background: none;
  border: none;
  cursor: pointer;
  z-index: 2;
  padding: 0;
  width: 40px;
  height: 40px;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: color 0.2s;
}
.simple-close:hover {
  color: #e53935;
}
.simple-modal-body {
  padding: 0;
}
.simple-framework-details {
  display: flex;
  flex-direction: column;
  gap: 12px;
  margin-top: 0;
}
.simple-detail-row {
  display: flex;
  flex-direction: row;
  align-items: center;
  justify-content: flex-start;
  gap: 32px;
  margin-bottom: 0;
}
.simple-detail-label {
  font-weight: 700;
  color: #222;
  font-size: 1.08rem;
  min-width: 180px;
  letter-spacing: -0.5px;
  margin-bottom: 0;
}
.simple-detail-value {
  font-size: 1.08rem;
  color: #444;
  font-weight: 400;
  margin-bottom: 0;
  word-break: break-word;
  flex: 1;
  margin-left: 0;
}
@media (max-width: 1100px) {
  .summary-card {
    max-width: 140px;
    font-size: 0.75rem;
    padding: 8px 4px;
  }
}
@media (max-width: 800px) {
  .summary-cards {
    gap: 4px;
  }
  .summary-card {
    max-width: 100px;
    font-size: 0.7rem;
    padding: 6px 2px;
  }
}
</style>