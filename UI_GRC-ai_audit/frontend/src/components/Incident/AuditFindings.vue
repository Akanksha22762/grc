<template>
  <div class="audit-findings-container">
    <div class="audit-findings-header">
      <h1>Audit Finding Incidents</h1>
      <div class="incident-actions">
        <!-- Export controls -->
        <div class="incident-export-controls">
          <select v-model="exportFormat" class="incident-export-format-select">
            <option value="xlsx">Excel (.xlsx)</option>
            <option value="csv">CSV (.csv)</option>
            <option value="pdf">PDF (.pdf)</option>
            <option value="json">JSON (.json)</option>
            <option value="xml">XML (.xml)</option>
            <option value="txt">Text (.txt)</option>
          </select>
          <button @click="exportAuditFindings" class="incident-export-btn" :disabled="isExporting">
            <span v-if="isExporting">Exporting...</span>
            <span v-else>Export</span>
          </button>
        </div>
        <button class="incident-refresh-btn" @click="fetchData">
          <i class="fas fa-sync"></i> Refresh
        </button>
      </div>
    </div>

    <div class="loading-container" v-if="loading">
      <div class="spinner"></div>
      <p>Loading audit findings...</p>
    </div>

    <div class="error-container" v-if="error">
      <i class="fas fa-exclamation-triangle"></i>
      <p>{{ error }}</p>
      <button @click="fetchData">Retry</button>
    </div>

    <div class="incident-findings-content" v-if="!loading && !error">
      <div class="incident-summary-cards">
        <div class="incident-summary-card open-card" :class="{ active: filterStatus === 'open' }" @click="filterByStatus('open')">
          <div class="card-icon open">
            <i class="fas fa-exclamation-circle"></i>
          </div>
          <div class="card-content">
            <h3>Open</h3>
            <div class="card-value">{{ summary.open || 0 }}</div>
          </div>
        </div>

        <div class="incident-summary-card assigned-card" :class="{ active: filterStatus === 'assigned' }" @click="filterByStatus('assigned')">
          <div class="card-icon assigned">
            <i class="fas fa-user-check"></i>
          </div>
          <div class="card-content">
            <h3>Assigned</h3>
            <div class="card-value">{{ summary.assigned || 0 }}</div>
          </div>
        </div>

        <div class="incident-summary-card closed-card" :class="{ active: filterStatus === 'closed' }" @click="filterByStatus('closed')">
          <div class="card-icon closed">
            <i class="fas fa-check-circle"></i>
          </div>
          <div class="card-content">
            <h3>Closed</h3>
            <div class="card-value">{{ summary.closed || 0 }}</div>
          </div>
        </div>

        <div class="incident-summary-card rejected-card" :class="{ active: filterStatus === 'rejected' }" @click="filterByStatus('rejected')">
          <div class="card-icon rejected">
            <i class="fas fa-times-circle"></i>
          </div>
          <div class="card-content">
            <h3>Rejected</h3>
            <div class="card-value">{{ summary.rejected || 0 }}</div>
          </div>
        </div>

        <div class="incident-summary-card mitigated-card" :class="{ active: filterStatus === 'scheduled' }" @click="filterByStatus('scheduled')">
          <div class="card-icon mitigated">
            <i class="fas fa-shield-alt"></i>
          </div>
          <div class="card-content">
            <h3>Mitigated to Risk</h3>
            <div class="card-value">{{ summary.mitigated || 0 }}</div>
          </div>
        </div>

        <div class="incident-summary-card total-card" :class="{ active: filterStatus === 'all' }" @click="filterByStatus('all')">
          <div class="card-icon total">
            <i class="fas fa-list-alt"></i>
          </div>
          <div class="card-content">
            <h3>Total Incidents</h3>
            <div class="card-value">{{ summary.total || 0 }}</div>
          </div>
        </div>
      </div>

      <!-- Search and Filters Controls -->
      <div class="incident-controls">
        <!-- Search input -->
        <div class="incident-search-controls">
          <DynamicalSearch
            v-model="searchQuery"
            placeholder="Search by title, ID, or description..."
            @input="applyFilters"
            @search="applyFilters"
          />
        </div>
        
        <!-- Filters below search -->
        <div class="incident-filters-wrapper">
          <div class="incident-filters">
            <CustomDropdown
              v-model="filterStatus"
              :config="statusFilterConfig"
              @change="applyFilters"
            />
            <CustomDropdown
              v-model="filterBusinessUnit"
              :config="businessUnitFilterConfig"
              @change="applyFilters"
            />
            <CustomDropdown
              v-model="filterCategory"
              :config="categoryFilterConfig"
              @change="applyFilters"
            />
            <CustomDropdown
              v-model="sortBy"
              :config="sortByConfig"
              @change="applyFilters"
            />
          </div>
        </div>
      </div>

      <div class="incident-findings-table" :class="{ 'dropdown-open': dropdownOpenFor !== null }">
        <table>
          <thead>
            <tr>
              <th>Incident ID</th>
              <th>Title</th>
              <th>Priority</th>
              <th>Status</th>
              <th>Business Unit</th>
              <th>Category</th>
              <th>Date</th>
              <th>Description</th>
              <th>Actions</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="(item, index) in findings" :key="index" :class="getRowClass(item.Status)">
              <td>{{ item.IncidentId }}</td>
              <td>{{ item.IncidentTitle }}</td>
              <td>{{ item.RiskPriority || 'N/A' }}</td>
              <td>
                <span 
                  class="status-badge" 
                  :class="getStatusClass(item.Status)"
                  style="display: inline-block !important; visibility: visible !important;"
                >
                  {{ item.Status || 'Open' }}
                </span>
              </td>
              <td>{{ item.AffectedBusinessUnit || 'N/A' }}</td>
              <td>{{ item.IncidentCategory || 'N/A' }}</td>
              <td>{{ formatDate(item.Date) }}</td>
              <td>{{ truncateText(item.Description, 50) }}</td>
              <td>
                <div class="action-buttons">
                  <template v-if="!item.Status || item.Status === 'Open'">
                    <button 
                      class="incident-action-icon"
                      @click="handleDropdownAction('assign', item)"
                      title="Assign as Incident"
                    >
                      <i class="fas fa-user-plus"></i>
                    </button>
                    <button 
                      class="incident-action-icon"
                      @click="handleDropdownAction('escalate', item)"
                      title="Escalate to Risk"
                    >
                      <i class="fas fa-arrow-up"></i>
                    </button>
                    <button 
                      class="incident-action-icon"
                      @click="handleDropdownAction('close', item)"
                      title="Close Incident"
                    >
                      <i class="fas fa-check-circle"></i>
                    </button>
                    <button 
                      class="view-details-btn-small"
                      @click="handleDropdownAction('view', item)"
                      title="View Details"
                    >
                      View Details
                    </button>
                  </template>
                  <template v-else>
                    <button 
                      class="view-details-btn-small"
                      @click="handleDropdownAction('view', item)"
                      title="View Details"
                    >
                      View Details
                    </button>
                  </template>
                </div>
              </td>
            </tr>
          </tbody>
        </table>
      </div>

      <div v-if="findings.length === 0" class="empty-state">
        <i class="fas fa-search"></i>
        <p>No audit finding incidents match your criteria.</p>
      </div>
    </div>

    <!-- Modal for Solve/Reject -->
    <div v-if="showModal && modalAction !== 'assign'" class="modal-overlay" @click="closeModal">
      <div class="modal-container" @click.stop>
        <button class="modal-close-btn" @click="closeModal">✕</button>
        <div class="modal-content">
          <div v-if="modalAction === 'solve'" class="solve-container">
            <div class="solve-icon">🔄</div>
            <h3 class="modal-title solve">Forwarded to Risk</h3>
            <p class="modal-subtitle">You will be directed to the Risk module</p>
            <div class="modal-footer">
              <button @click="confirmSolve" class="modal-btn confirm-btn">Confirm Forward</button>
              <button @click="closeModal" class="modal-btn cancel-btn">Cancel</button>
            </div>
          </div>
          
          <div v-else-if="modalAction === 'close'" class="closed-container">
            <div class="closed-icon">✔</div>
            <h3 class="modal-title closed">CLOSED</h3>
            <div class="modal-footer">
              <button @click="confirmClose" class="modal-btn close-btn">Confirm Close</button>
              <button @click="closeModal" class="modal-btn cancel-btn">Cancel</button>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Assignment Workflow Section -->
    <div v-if="showAssignmentWorkflow" class="assignment-workflow-section">
      <div class="assignment-header">
        <button class="back-btn" @click="closeAssignmentWorkflow">
          <i class="fas fa-arrow-left"></i> Back to Audit Findings
        </button>
      </div>
      <div class="assignment-body">
        <div class="incident-summary">
          <h3>{{ selectedIncident.IncidentTitle || 'Incident #' + selectedIncident.IncidentId }}</h3>
          <div class="incident-details">
            <p><strong>ID:</strong> {{ selectedIncident.IncidentId }}</p>
            <p><strong>Priority:</strong> {{ selectedIncident.RiskPriority }}</p>
            <p><strong>Origin:</strong> {{ selectedIncident.Origin }}</p>
          </div>
        </div>

        <!-- User Selection -->
        <div class="user-selection">
          <h3>Assignment Details</h3>
          <div class="user-form">
              <div class="form-group">
                <label for="assigner">Assigner:</label>
                <div class="current-user-display">
                  <span class="current-user-name">{{ currentUserName || 'Loading...' }}</span>
                  <span class="current-user-note">(You - Current User)</span>
                </div>
              </div>
              
              <div class="form-group">
                <label for="reviewer">Reviewer:</label>
                <select v-model="selectedReviewer" id="reviewer" class="assign-select" required>
                  <option value="">Select Reviewer</option>
                  <option v-for="user in availableUsers" :key="user.id" :value="user.id">
                    {{ user.name }}
                  </option>
                </select>
            </div>
          </div>
        </div>
        
        <!-- Mitigation Workflow -->
        <div class="mitigation-workflow">
          <h3>Mitigation Steps</h3>
          <!-- Existing Mitigation Steps -->
          <div v-if="mitigationSteps.length" class="workflow-timeline">
            <div v-for="(step, index) in mitigationSteps" :key="index" class="workflow-step">
              <div class="step-number">{{ index + 1 }}</div>
              <div class="step-content">
                <textarea 
                  v-model="step.description" 
                  class="mitigation-textarea"
                  placeholder="Enter mitigation step description"
                ></textarea>
                <div class="step-actions">
                  <button @click="removeMitigationStep(index)" class="remove-step-btn">
                    <i class="fas fa-trash"></i> Remove
                  </button>
                </div>
              </div>
            </div>
          </div>
          <div v-else class="no-mitigations">
            <p>No mitigation steps found for this incident. Add steps below.</p>
          </div>
          
          <!-- Add New Mitigation Step -->
          <div class="add-mitigation">
            <textarea 
              v-model="newMitigationStep" 
              class="mitigation-textarea"
              placeholder="Enter mitigation step description(s). You can add multiple steps by separating them with commas or new lines."
            ></textarea>
            <button @click="addMitigationStep" class="add-step-btn" :disabled="!newMitigationStep.trim()">
              <i class="fas fa-plus"></i> Add Mitigation Step
            </button>
          </div>
          
          <!-- Due Date Input -->
          <div class="due-date-section">
            <h4>Due Date for Mitigation Completion</h4>
            <input 
              type="date" 
              v-model="mitigationDueDate" 
              class="due-date-input" 
              :min="getTodayDate()"
            />
          </div>

          <!-- Assignment Notes -->
          <div class="assignment-notes-section">
            <h4>Assignment Notes (Optional)</h4>
                <textarea 
                  v-model="assignmentNotes" 
              class="assignment-notes-textarea"
                  placeholder="Add any specific instructions or notes for the assignees..."
                  rows="3"
                ></textarea>
            </div>
            
          <!-- Submit Section -->
          <div class="assignment-actions">
              <button 
              @click="confirmAssignmentWorkflow" 
              class="submit-assignment-btn"
              :disabled="!selectedReviewer || mitigationSteps.length === 0 || !mitigationDueDate"
              >
              <i class="fas fa-user-plus"></i> Assign Incident with Mitigations
              </button>
          </div>
        </div>
      </div>
    </div>

    <!-- Popup Modal -->
    <PopupModal />
  </div>
</template>

<script>
import { ref, onMounted, onUnmounted } from 'vue';
import { useRouter } from 'vue-router';
import axios from 'axios';
import { API_ENDPOINTS } from '../../config/api.js';
import '@fortawesome/fontawesome-free/css/all.min.css';
import { PopupModal, PopupService } from '@/modules/popup';
import DynamicalSearch from '@/components/Dynamicalsearch.vue';
import CustomDropdown from '@/components/CustomDropdown.vue';
import { SessionUtils } from '@/utils/accessUtils';

export default {
  name: 'AuditFindings',
  components: {
    PopupModal,
    DynamicalSearch,
    CustomDropdown
  },
  setup() {
    const router = useRouter();
    const findings = ref([]);
    const loading = ref(true);
    const error = ref(null);
    const summary = ref({});
    
    // Modal and workflow state
    const showModal = ref(false);
    const modalAction = ref(''); // 'solve', 'reject', or 'assign'
    const selectedIncident = ref(null);
    const showAssignmentWorkflow = ref(false);
    
    // Assignment related data
    const selectedReviewer = ref('');
    const assignmentNotes = ref('');
    const availableUsers = ref([]);
    
    // Current user data
    const currentUser = ref(null);
    const currentUserName = ref('');
    
    // Mitigation workflow data
    const mitigationSteps = ref([]);
    const newMitigationStep = ref('');
    const mitigationDueDate = ref('');
    
    // Filters
    const filterStatus = ref('all');
    const filterBusinessUnit = ref('all');
    const filterCategory = ref('all');
    const sortBy = ref('Date');
    
    // Export controls
    const exportFormat = ref('xlsx');
    const isExporting = ref(false);
    
    // Dropdown state
    const dropdownOpenFor = ref(null);
    
    // Search query
    const searchQuery = ref('');
    
    // Business units and categories data
    const businessUnits = ref([]);
    const categories = ref([]);
    
    // Filter configurations
    const statusFilterConfig = {
      name: 'Status',
      values: [
        { value: 'all', label: 'All Status' },
        { value: 'open', label: 'Open' },
        { value: 'assigned', label: 'Assigned' },
        { value: 'closed', label: 'Closed' },
        { value: 'rejected', label: 'Rejected' },
        { value: 'scheduled', label: 'Escalated to Risk' }
      ],
      defaultValue: 'all'
    };

    const sortByConfig = {
      name: 'Sort By',
      values: [
        { value: 'Date', label: 'Date (Newest First)' },
        { value: 'IncidentTitle', label: 'Title' },
        { value: 'RiskPriority', label: 'Priority' },
        { value: 'Status', label: 'Status' }
      ],
      defaultValue: 'Date'
    };

    const businessUnitFilterConfig = ref({
      name: 'Business Unit',
      values: [
        { value: 'all', label: 'All Business Units' }
      ],
      defaultValue: 'all'
    });

    const categoryFilterConfig = ref({
      name: 'Category',
      values: [
        { value: 'all', label: 'All Categories' }
      ],
      defaultValue: 'all'
    });
    
    // Fetch data from the API
    const fetchData = async () => {
      loading.value = true;
      error.value = null;
      
      try {
        const params = {};
        
        // Apply status filter if not 'all'
        if (filterStatus.value !== 'all') {
          params.status = filterStatus.value;
        }

        // Apply business unit filter if not 'all'
        if (filterBusinessUnit.value !== 'all') {
          params.business_unit = filterBusinessUnit.value;
        }

        // Apply category filter if not 'all'
        if (filterCategory.value !== 'all') {
          params.category = filterCategory.value;
        }
        
        // Apply sorting
        params.sort = sortBy.value;
        params.order = sortBy.value === 'Date' ? 'desc' : 'asc';
        
        // Apply search query
        if (searchQuery.value) {
          params.search = searchQuery.value;
        }
        
        const response = await axios.get(API_ENDPOINTS.AUDIT_FINDINGS, { params });
        
        if (response.data && response.data.success) {
          findings.value = response.data.data || [];
          summary.value = response.data.summary || {};
        } else {
          throw new Error(response.data?.message || 'Failed to load audit finding incidents');
        }
      } catch (err) {
        console.error('Error fetching audit finding incidents:', err);
        error.value = err.message || 'Failed to load audit finding incidents. Please try again.';
      } finally {
        loading.value = false;
      }
    };
    
    // Apply filters and sorting
    const applyFilters = () => {
      fetchData();
    };
    
    // Filter by status when clicking on summary cards
    const filterByStatus = (status) => {
      filterStatus.value = status;
      applyFilters();
    };
    
    // Utility functions for styling
    const getRowClass = (status) => {
      if (!status || status === 'Open') return 'row-open';
      if (status === 'Assigned') return 'row-assigned';
      if (status === 'Closed') return 'row-closed';
      if (status === 'Rejected') return 'row-rejected';
      if (status === 'Scheduled') return 'row-escalated';
      return '';
    };
    
    const getStatusClass = (status) => {
      if (!status || status === 'Open') return 'status-open';
      if (status === 'Assigned') return 'status-assigned';
      if (status === 'Closed') return 'status-closed';
      if (status === 'Rejected') return 'status-rejected';
      if (status === 'Scheduled') return 'status-escalated';
      return '';
    };
    
    // Navigate to audit finding details
    const viewDetails = (item) => {
      router.push(`/incident/audit-finding-details/${item.IncidentId}`);
    };
    
    // Modal and workflow methods
    const openSolveModal = (incident) => {
      selectedIncident.value = incident;
      modalAction.value = 'solve';
      showModal.value = true;
    };
    
    const openRejectModal = (incident) => {
      selectedIncident.value = incident;
      modalAction.value = 'reject';
      showModal.value = true;
    };
    
    const openAssignModal = (incident) => {
      selectedIncident.value = incident;
      showAssignmentWorkflow.value = true;
      // Reset assignment form
      selectedReviewer.value = '';
      assignmentNotes.value = '';
      newMitigationStep.value = '';
      mitigationDueDate.value = '';
      
      // Fetch users for assignment
      fetchUsers();
      
      // Load existing mitigation steps from the incident's Mitigation field
      console.log('Selected incident:', incident);
      console.log('Incident Mitigation field:', incident.Mitigation);
      loadExistingMitigations(incident);
    };
    
    const closeModal = () => {
      showModal.value = false;
      selectedIncident.value = null;
      // Reset assignment form data
      selectedReviewer.value = '';
      assignmentNotes.value = '';
    };
    
    const closeAssignmentWorkflow = () => {
      showAssignmentWorkflow.value = false;
      selectedIncident.value = null;
      // Reset assignment form data
      selectedReviewer.value = '';
      assignmentNotes.value = '';
      mitigationSteps.value = [];
      newMitigationStep.value = '';
      mitigationDueDate.value = '';
    };
    
    const addMitigationStep = () => {
      if (!newMitigationStep.value.trim()) return;
      
      // Split by commas or newlines to allow multiple steps at once
      const steps = newMitigationStep.value.split(/[,\n]/).filter(step => step.trim());
      
      steps.forEach(step => {
        mitigationSteps.value.push({
          description: step.trim(),
          status: 'Not Started'
        });
      });
      
      newMitigationStep.value = '';
    };
    
    const removeMitigationStep = (index) => {
      mitigationSteps.value.splice(index, 1);
    };
    
    const getTodayDate = () => {
      const today = new Date();
      const year = today.getFullYear();
      const month = String(today.getMonth() + 1).padStart(2, '0');
      const day = String(today.getDate()).padStart(2, '0');
      return `${year}-${month}-${day}`;
    };
    
    const loadExistingMitigations = (incident) => {
      // Initialize with empty array
      mitigationSteps.value = [];
      
      // Check if incident has existing mitigation data
      if (incident.Mitigation) {
        try {
          let mitigationData = incident.Mitigation;
          
          // If it's a string, try to parse it as JSON
          if (typeof mitigationData === 'string') {
            // Check if it's JSON format
            if (mitigationData.trim().startsWith('{') || mitigationData.trim().startsWith('[')) {
              try {
                mitigationData = JSON.parse(mitigationData);
              } catch (e) {
                // If JSON parsing fails, treat as plain text
                console.log('Mitigation data is not JSON, treating as plain text');
              }
            }
          }
          
          // Handle different mitigation data formats
          if (typeof mitigationData === 'string') {
            // Plain text - split by lines, commas, or use as single step
            const steps = mitigationData.split(/[,\n]/).filter(step => step.trim());
            mitigationSteps.value = steps.map((step) => ({
              description: step.trim(),
              status: 'Not Started'
            }));
          } else if (Array.isArray(mitigationData)) {
            // Array format
            mitigationSteps.value = mitigationData.map(item => ({
              description: typeof item === 'string' ? item : (item.description || item.title || 'Mitigation step'),
              status: item.status || 'Not Started'
            }));
          } else if (typeof mitigationData === 'object') {
            // Object format (like {"1": "Step 1", "2": "Step 2"})
            mitigationSteps.value = Object.values(mitigationData).map(step => ({
              description: typeof step === 'string' ? step : (step.description || step.title || 'Mitigation step'),
              status: step.status || 'Not Started'
            }));
          }
          
          console.log('Loaded existing mitigation steps:', mitigationSteps.value);
        } catch (error) {
          console.error('Error parsing mitigation data:', error);
          // Fallback: treat as plain text
          mitigationSteps.value = [{
            description: incident.Mitigation,
            status: 'Not Started'
          }];
        }
      }
      
      // If no mitigation steps were loaded, start with empty array
      if (mitigationSteps.value.length === 0) {
        console.log('No existing mitigation steps found');
      }
    };
    
    const confirmAssignmentWorkflow = () => {
      // Validate reviewer selection
      if (!selectedReviewer.value) {
        PopupService.error('Please select a reviewer');
        return;
      }

      // Auto-set current user as assigner
      const currentUserId = currentUser.value?.user_id;
      if (!currentUserId) {
        PopupService.error('Unable to identify current user. Please refresh and try again.');
        return;
      }

      // Check if current user is trying to assign to themselves as reviewer
      if (currentUserId === selectedReviewer.value.toString()) {
        PopupService.error('You cannot assign yourself as both assigner and reviewer');
        return;
      }

      if (mitigationSteps.value.length === 0) {
        PopupService.error('Please add at least one mitigation step');
        return;
      }

      if (!mitigationDueDate.value) {
        PopupService.error('Please select a due date');
        return;
      }

      console.log('Assigning incident:', selectedIncident.value.IncidentId);

      // Find reviewer details - assigner is automatically the current user
      const reviewer = availableUsers.value.find(user => user.id === selectedReviewer.value);

      // Convert mitigations to the expected JSON format
      const mitigationsJson = {};
      mitigationSteps.value.forEach((step, index) => {
        mitigationsJson[index + 1] = step.description;
      });

      // Update incident with assignment details and mitigations
      axios.put(API_ENDPOINTS.INCIDENT_ASSIGN(selectedIncident.value.IncidentId), {
        status: 'In Progress',
        assigner_id: currentUserId,
        assigner_name: currentUserName.value,
        reviewer_id: selectedReviewer.value,
        reviewer_name: reviewer.name,
        assignment_notes: assignmentNotes.value,
        assigned_date: new Date().toISOString(),
        mitigations: mitigationsJson,
        due_date: mitigationDueDate.value
      })
      .then(response => {
        console.log('Incident assigned successfully - API response:', response.data);
        
        // Show success popup
        PopupService.success(`Incident ${selectedIncident.value.IncidentId} assigned successfully with mitigation steps!`);
        
        // Refresh the audit findings data
        fetchData();
        
        // Close workflow and redirect
        closeAssignmentWorkflow();
        setTimeout(() => {
          router.push('/incident/incident');
        }, 2000);
      })
      .catch(err => {
        console.error('Error assigning incident:', err);
        PopupService.error('Failed to assign incident. Please try again.');
      });
    };
    
    const confirmSolve = (incident) => {
      console.log('Escalating incident to risk:', incident.IncidentId);
      
      // Update incident status to "Scheduled"
      axios.put(API_ENDPOINTS.INCIDENT_STATUS(incident.IncidentId), {
        status: 'Scheduled'
      })
      .then(response => {
        console.log('Incident escalated to risk - API response:', response.data);
        
        // Check if the response indicates success
        if (response.data.success) {
          // Show success popup
          PopupService.success(`Incident #${incident.IncidentId} escalated to Risk successfully!`);
          
          // Refresh the audit findings data
          fetchData();
          
          // Close modal and redirect after 2 seconds
          closeModal();
          setTimeout(() => {
            router.push('/incident/incident');
          }, 2000);
        } else {
          // Handle unsuccessful response
          console.error('API returned unsuccessful response:', response.data);
          PopupService.error(response.data.message || 'Failed to escalate incident. Please try again.');
        }
      })
      .catch(err => {
        console.error('Error updating incident status:', err);
        console.error('Error details:', err.response);
        console.error('Error message:', err.message);
        PopupService.error('Failed to escalate incident. Please try again.');
      });
    };
    
    const confirmReject = () => {
      console.log('Rejecting incident:', selectedIncident.value.IncidentId);
      
      // Update incident status to "Rejected"
      axios.put(API_ENDPOINTS.INCIDENT_STATUS(selectedIncident.value.IncidentId), {
        status: 'Rejected',
        rejection_source: 'INCIDENT'
      })
      .then(response => {
        console.log('Incident rejected - API response:', response.data);
        
        // Check if the response indicates success
        if (response.data.success) {
          // Show success popup
          PopupService.success(`Incident ${selectedIncident.value.IncidentId} rejected successfully!`);
          
          // Refresh the audit findings data
          fetchData();
          
          // Close modal and redirect after 2 seconds
          closeModal();
          setTimeout(() => {
            router.push('/incident/incident');
          }, 2000);
        } else {
          // Handle unsuccessful response
          console.error('API returned unsuccessful response:', response.data);
          PopupService.error(response.data.message || 'Failed to reject incident. Please try again.');
        }
      })
      .catch(err => {
        console.error('Error updating incident status:', err);
        console.error('Error details:', err.response);
        console.error('Error message:', err.message);
        PopupService.error('Failed to reject incident. Please try again.');
      });
    };
    
    // Fetch users for assignment
    const fetchUsers = async () => {
      try {
        const response = await axios.get(API_ENDPOINTS.USERS);
        // Map the API response to match the expected frontend structure
        availableUsers.value = response.data.map(user => ({
          id: user.UserId,
          name: user.UserName,
          role: user.role
        }));
        console.log('Fetched users:', availableUsers.value);
        } catch (err) {
        console.error('Failed to fetch users:', err);
        // Keep empty array if fetch fails
        availableUsers.value = [];
      }
    };

    // Fetch business units from database
    const fetchBusinessUnits = async () => {
      try {
        const response = await axios.get(API_ENDPOINTS.CATEGORY_BUSINESS_UNITS, {
          params: { source: 'BusinessUnit' }
        });
        
        if (response.data && response.data.success) {
          businessUnits.value = response.data.data || [];
          // Update filter config with fetched business units
          businessUnitFilterConfig.value.values = [
            { value: 'all', label: 'All Business Units' },
            ...businessUnits.value.map(unit => ({
              value: unit.value,
              label: unit.value
            }))
          ];
        }
      } catch (err) {
        console.error('Failed to fetch business units:', err);
        businessUnits.value = [];
      }
    };

    // Fetch categories from database
    const fetchCategories = async () => {
      try {
        const response = await axios.get(API_ENDPOINTS.CATEGORY_BUSINESS_UNITS, {
          params: { source: 'Categories' }
        });
        
        if (response.data && response.data.success) {
          categories.value = response.data.data || [];
          // Update filter config with fetched categories
          categoryFilterConfig.value.values = [
            { value: 'all', label: 'All Categories' },
            ...categories.value.map(category => ({
              value: category.value,
              label: category.value
            }))
          ];
        }
      } catch (err) {
        console.error('Failed to fetch categories:', err);
        categories.value = [];
      }
    };
    

    
    // Format date for display
    const formatDate = (dateString) => {
      if (!dateString) return 'N/A';
      
      const date = new Date(dateString);
      return date.toLocaleString('en-US', {
        year: 'numeric',
        month: 'short',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
      });
    };
    
    // Truncate long text
    const truncateText = (text, maxLength) => {
      if (!text) return 'N/A';
      return text.length > maxLength ? text.substring(0, maxLength) + '...' : text;
    };
    
    // Export audit findings
    const exportAuditFindings = async () => {
      isExporting.value = true;
      
      // Determine what to export - current filtered findings
      const dataToExport = findings.value;
      
      try {
        const response = await axios.post(API_ENDPOINTS.AUDIT_FINDINGS_EXPORT, {
          file_format: exportFormat.value,
          data: JSON.stringify(dataToExport),
          user_id: 'audit_user', // You might want to get this from your auth system
          options: JSON.stringify({
            filters: {
              filterStatus: filterStatus.value,
              sortBy: sortBy.value
            }
          })
        });
        
        console.log('Export successful:', response.data);
        
        // Check if we have a file URL
        if (response.data && response.data.file_url) {
          // Try to open the file URL in a new tab, fallback to download if it fails
          try {
            const newWindow = window.open(response.data.file_url, '_blank');
            if (newWindow) {
              PopupService.success('Export completed successfully! File opened in new tab.');
            } else {
              // Fallback to download if popup is blocked
              const link = document.createElement('a');
              link.href = response.data.file_url;
              link.setAttribute('download', response.data.file_name || `audit_findings.${exportFormat.value}`);
              document.body.appendChild(link);
              link.click();
              document.body.removeChild(link);
              PopupService.success('Export completed successfully! File downloaded.');
            }
          } catch (downloadErr) {
            // Fallback to download if window.open fails
            const link = document.createElement('a');
            link.href = response.data.file_url;
            link.setAttribute('download', response.data.file_name || `audit_findings.${exportFormat.value}`);
            document.body.appendChild(link);
            link.click();
            document.body.removeChild(link);
            PopupService.success('Export completed successfully! File downloaded.');
            console.error(downloadErr);
          }
        }
        
      } catch (err) {
        console.error('Export failed:', err);
        PopupService.error('Export failed. Please try again.');
      } finally {
        isExporting.value = false;
      }
    };
    
    // Dropdown methods
    const toggleActionDropdown = (index) => {
      if (dropdownOpenFor.value === index) {
        dropdownOpenFor.value = null;
        return;
      }
      
      dropdownOpenFor.value = index;
    };
    
    const closeAllDropdowns = () => {
      dropdownOpenFor.value = null;
    };

    // Close dropdown when clicking outside
    const handleClickOutside = (event) => {
      if (!event.target.closest('.actions-dropdown')) {
        closeAllDropdowns();
      }
    };
    
    const handleDropdownAction = (action, item) => {
      closeAllDropdowns();
      
      switch (action) {
        case 'view':
          viewDetails(item);
          break;
        case 'assign':
          openAssignModal(item);
          break;
        case 'escalate':
          PopupService.confirm(
            `Are you sure you want to escalate Incident #${item.IncidentId} to Risk? This will forward the incident to the Risk module for further evaluation and mitigation.`,
            'Escalate to Risk',
            () => confirmSolve(item)
          );
          break;
        case 'close':
          PopupService.confirm(
            `Are you sure you want to close Incident #${item.IncidentId}? This action cannot be undone.`,
            'Close Incident',
            () => confirmClose(item)
          );
          break;
      }
    };
    
    const openCloseModal = (incident) => {
      selectedIncident.value = incident;
      modalAction.value = 'close';
      showModal.value = true;
    };

    const confirmClose = (incident) => {
      axios.put(API_ENDPOINTS.INCIDENT_STATUS(incident.IncidentId), {
        status: 'Closed',
        close_source: 'INCIDENT'
      })
      .then(response => {
        console.log('Incident closed - API response:', response.data);
        
        // Check if the response indicates success
        if (response.data.success) {
          PopupService.success(`Incident #${incident.IncidentId} closed successfully!`, 'Incident Closed');
          fetchData();
        } else {
          // Handle unsuccessful response
          console.error('API returned unsuccessful response:', response.data);
          PopupService.error(response.data.message || 'Failed to close incident. Please try again.');
        }
      })
      .catch(error => {
        console.error('Error closing incident:', error);
        console.error('Error details:', error.response);
        console.error('Error message:', error.message);
        PopupService.error('Failed to close incident. Please try again.');
      });
    };
    
    // Load current user information
    const loadCurrentUser = () => {
      console.log('Loading current user for audit findings assignment...');
      try {
        // Get current user from session
        currentUser.value = SessionUtils.getUserSession();
        console.log('Current user session data:', currentUser.value);
        
        if (currentUser.value && currentUser.value.name) {
          currentUserName.value = currentUser.value.name;
          console.log('Set current user name to:', currentUserName.value);
        } else {
          console.warn('No current user name found in session, using fallback');
          currentUserName.value = 'Current User';
        }
      } catch (error) {
        console.error('Error loading current user:', error);
        currentUserName.value = 'Current User';
      }
    };

    onMounted(() => {
      loadCurrentUser();
      fetchData();
      fetchUsers();
      fetchBusinessUnits();
      fetchCategories();
      
      // Close dropdowns when clicking outside
      document.addEventListener('click', handleClickOutside);
    });

    // Cleanup on unmount
    onUnmounted(() => {
      document.removeEventListener('click', handleClickOutside);
    });
    
    return {
      findings,
      loading,
      error,
      summary,
      statusFilterConfig,
      sortByConfig,
      businessUnitFilterConfig,
      categoryFilterConfig,
      
      // Modal and workflow state
      showModal,
      modalAction,
      selectedIncident,
      showAssignmentWorkflow,
      
      // Assignment related data
      selectedReviewer,
      assignmentNotes,
      availableUsers,
      
      // Current user data
      currentUser,
      currentUserName,
      
      // Mitigation workflow data
      mitigationSteps,
      newMitigationStep,
      mitigationDueDate,

      filterStatus,
      filterBusinessUnit,
      filterCategory,
      sortBy,
      exportFormat,
      isExporting,
      
      // Dropdown state
      dropdownOpenFor,
      
      // Search query
      searchQuery,
      
      fetchData,
      fetchUsers,
      fetchBusinessUnits,
      fetchCategories,
      loadCurrentUser,
      applyFilters,
      filterByStatus,
      getRowClass,
      getStatusClass,
      viewDetails,
      
      // Dropdown methods
      toggleActionDropdown,
      closeAllDropdowns,
      handleDropdownAction,
      
      // Modal and workflow methods
      openSolveModal,
      openRejectModal,
      openAssignModal,
      closeModal,
      closeAssignmentWorkflow,
      addMitigationStep,
      removeMitigationStep,
      getTodayDate,
      loadExistingMitigations,
      confirmAssignmentWorkflow,
      confirmSolve,
      confirmReject,
      openCloseModal,
      confirmClose,

      formatDate,
      truncateText,
      exportAuditFindings
    };
  }
};
</script>

<style scoped>
@import './AuditFindings.css';

/* Current user display styles */
.current-user-display {
  padding: 12px 15px;
  background-color: #f8f9fa;
  border: 2px solid #e3f2fd;
  border-radius: 6px;
  display: flex;
  align-items: center;
  gap: 8px;
}

.current-user-name {
  font-weight: 600;
  color: #1976d2;
  font-size: 14px;
}

.current-user-note {
  font-size: 12px;
  color: #666;
  font-style: italic;
}
</style> 