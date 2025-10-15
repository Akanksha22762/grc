<template>
  <div class="incident-view-container">
    <div class="incident-view-header">
      <h2 class="incident-view-title">Incident Management</h2>
      <div class="incident-header-actions">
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
          <button @click="exportIncidents" class="incident-export-btn" :disabled="isExporting">
            <span v-if="isExporting">Exporting...</span>
            <span v-else>Export</span>
          </button>
        </div>
      </div>
    </div>
    
    <div class="incident-list-wrapper">
      <!-- Loading State -->
      <div v-if="isLoadingIncidents" class="incident-loading-container">
       
      </div>

      <!-- Search Section (no filter-controls container) -->
      <div v-else class="incident-search-section">
        <DynamicSearchBar
          v-model="searchQuery"
          placeholder="Search by ID, title, origin, priority, incident category, status, or date..."
          @input="filterIncidents"
          @search="performSearch"
        />
        <!-- Filter Dropdowns -->
        <div class="incident-filter-controls">
          <select v-model="selectedFramework" @change="onFrameworkChange">
            <option value="">All Frameworks</option>
            <option v-for="fw in frameworks" :key="fw.id" :value="fw.id">{{ fw.name }}</option>
          </select>
          <select v-model="selectedPolicy" @change="onPolicyChange">
            <option value="">All Policies</option>
            <option v-for="policy in policies" :key="policy.id" :value="policy.id">{{ policy.name }}</option>
          </select>
          <select v-model="selectedSubPolicy" @change="onSubPolicyChange">
            <option value="">All Subpolicies</option>
            <option v-for="sub in subpolicies" :key="sub.id" :value="sub.id">{{ sub.name }}</option>
          </select>
          <select v-model="selectedPriority" @change="onPriorityChange">
            <option value="">All Priorities</option>
            <option v-for="priority in priorities" :key="priority" :value="priority">{{ priority }}</option>
          </select>
          <select v-model="selectedBusinessUnit" @change="onBusinessUnitChange">
            <option value="">All Business Units</option>
            <option v-for="businessUnit in businessUnits" :key="businessUnit" :value="businessUnit">{{ businessUnit }}</option>
          </select>
          <select v-model="selectedBusinessCategory" @change="onBusinessCategoryChange">
            <option value="">All Categories</option>
            <option v-for="category in businessCategories" :key="category" :value="category">{{ category }}</option>
          </select>
        </div>
        
        <!-- Debug Filter Info (remove in production) -->
        <div v-if="false" class="incident-debug-info" style="background: #f0f0f0; padding: 10px; margin: 10px 0; border-radius: 4px; font-size: 12px;">
          <strong>Debug Info:</strong><br>
          Framework: {{ selectedFramework || 'None' }}<br>
          Policy: {{ selectedPolicy || 'None' }}<br>
          SubPolicy: {{ selectedSubPolicy || 'None' }}<br>
          Priority: {{ selectedPriority || 'None' }}<br>
          Frameworks loaded: {{ frameworks.length }}<br>
          Policies loaded: {{ policies.length }}<br>
          Subpolicies loaded: {{ subpolicies.length }}<br>
          Incidents loaded: {{ incidents.length }}
        </div>
        
        <!-- Clear Filters Button -->
        <div class="incident-clear-filters">
          <button 
            @click="clearAllFilters" 
            class="incident-clear-btn"
            :disabled="!hasActiveFilters"
          >
            <i class="fas fa-times"></i> Clear All Filters
          </button>
        </div>
      </div>

      <!-- Custom Incident Table -->
      <div v-if="!isLoadingIncidents" class="incident-table-container">
        <div class="incident-table-wrapper">
          <table class="incident-table">
            <thead>
              <tr class="incident-table-header">
                <th class="incident-header-cell id-header" @click="setSortField('IncidentId')">
                  ID
                  <span v-if="sortField === 'IncidentId'" class="sort-indicator">
                    <i :class="sortOrder === 'asc' ? 'fas fa-sort-up' : 'fas fa-sort-down'"></i>
                  </span>
                </th>
                <th class="incident-header-cell title-header" @click="setSortField('IncidentTitle')">
                  Title
                  <span v-if="sortField === 'IncidentTitle'" class="sort-indicator">
                    <i :class="sortOrder === 'asc' ? 'fas fa-sort-up' : 'fas fa-sort-down'"></i>
                  </span>
                </th>
                <th class="incident-header-cell origin-header" @click="setSortField('Origin')">
                  Origin
                  <span v-if="sortField === 'Origin'" class="sort-indicator">
                    <i :class="sortOrder === 'asc' ? 'fas fa-sort-up' : 'fas fa-sort-down'"></i>
                  </span>
                </th>
                <th class="incident-header-cell priority-header" @click="setSortField('RiskPriority')">
                  Priority
                  <span v-if="sortField === 'RiskPriority'" class="sort-indicator">
                    <i :class="sortOrder === 'asc' ? 'fas fa-sort-up' : 'fas fa-sort-down'"></i>
                  </span>
                </th>
                <th class="incident-header-cell incidentcategory-header">
                  Incident Category
                </th>
                <th class="incident-header-cell date-header" @click="setSortField('Date')">
                  Date
                  <span v-if="sortField === 'Date'" class="sort-indicator">
                    <i :class="sortOrder === 'asc' ? 'fas fa-sort-up' : 'fas fa-sort-down'"></i>
                  </span>
                </th>
                <th class="incident-header-cell status-header" @click="setSortField('Status')" style="width: 30px !important; min-width: 30px !important; max-width: 30px !important;">
                  Status
                  <span v-if="sortField === 'Status'" class="sort-indicator">
                    <i :class="sortOrder === 'asc' ? 'fas fa-sort-up' : 'fas fa-sort-down'"></i>
                  </span>
                </th>
                <th class="incident-header-cell business-unit-header" @click="setSortField('AffectedBusinessUnit')">
                  Business Unit
                  <span v-if="sortField === 'AffectedBusinessUnit'" class="sort-indicator">
                    <i :class="sortOrder === 'asc' ? 'fas fa-sort-up' : 'fas fa-sort-down'"></i>
                  </span>
                </th>
                <th class="incident-header-cell actions-header">Actions</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="incident in incidents" :key="incident.IncidentId" class="incident-table-row">
                <td class="incident-table-cell incident-id-cell">
                  {{ incident.IncidentId }}
                </td>
                <td class="incident-table-cell incident-title-cell">
                  <router-link :to="`/incident/${incident.IncidentId}`" class="incident-title-link">
                    {{ incident.IncidentTitle }}
                  </router-link>
                </td>
                <td class="incident-table-cell incident-origin-cell">
                  {{ incident.Origin }}
                </td>
                <td class="incident-table-cell incident-priority-cell">
                  {{ incident.RiskPriority }}
                </td>
                <td class="incident-table-cell incident-incidentcategory-cell">
                  <span :class="getIncidentCategoryClass(incident.IncidentCategory)">
                    {{ incident.IncidentCategory || 'N/A' }}
                  </span>
                </td>
                <td class="incident-table-cell incident-date-cell">
                  {{ formatDate(incident.Date) }}
                </td>
                <td class="incident-table-cell incident-status-cell" style="width: 30px !important; min-width: 30px !important; max-width: 30px !important;">
                  <span :class="getIncidentStatusClass(incident.Status)">
                    {{ getStatusDisplayText(incident.Status) }}
                  </span>
                </td>
                <td class="incident-table-cell incident-business-unit-cell">
                  {{ incident.AffectedBusinessUnit || 'N/A' }}
                </td>
                <td class="incident-table-cell incident-actions-cell">
                  <!-- Handle all possible status values -->
                  <div v-if="incident.Status === 'Scheduled'">
                    Mitigated to Risk
                  </div>
                  <div v-else-if="incident.Status === 'Rejected'">
                    {{ incident.RejectionSource === 'RISK' ? 'Rejected from Risk' : 'Rejected as Incident' }}
                  </div>
                  <div v-else-if="incident.Status === 'Assigned'">
                    Assigned
                  </div>
                  <div v-else-if="incident.Status === 'Approved'">
                    Approved
                  </div>
                  <div v-else-if="incident.Status === 'Active'">
                    Active
                  </div>
                  <div v-else-if="incident.Status === 'Under Review' || incident.Status === 'PENDING REVIEW'">
                    Pending Review
                  </div>
                  <div v-else-if="incident.Status === 'Completed'">
                    Completed
                  </div>
                  <div v-else-if="incident.Status === 'Closed'">
                    Closed
                  </div>
                  <div v-else-if="incident.Status === 'Open' || !incident.Status || incident.Status.trim() === ''">
                    <div class="incident-actions-container">
                      <button 
                        class="incident-action-icon"
                        @click="handleDropdownAction('assign', incident)"
                        title="Assign as Incident"
                      >
                        <i class="fas fa-user-plus"></i>
                      </button>
                      <button 
                        class="incident-action-icon"
                        @click="handleDropdownAction('escalate', incident)"
                        title="Escalate to Risk"
                      >
                        <i class="fas fa-arrow-up"></i>
                      </button>
                      <button 
                        class="incident-action-icon"
                        @click="handleDropdownAction('close', incident)"
                        title="Close Incident"
                      >
                        <i class="fas fa-times"></i>
                      </button>
                    </div>
                  </div>
                  <div v-else-if="incident.Status && incident.Status.trim() !== ''">
                    <!-- Show any other status that exists -->
                    {{ incident.Status }}
                  </div>
                </td>
              </tr>
            </tbody>
          </table>
        </div>

        <!-- Custom Pagination -->
        <div class="incident-pagination-container">
          <div class="incident-pagination-info">
            <span class="incident-results-info">
              Showing {{ ((currentPage - 1) * incidentsPerPage) + 1 }} to 
              {{ Math.min(currentPage * incidentsPerPage, totalIncidents) }} of 
              {{ totalIncidents }} incidents
            </span>
          </div>
          
          <div class="incident-pagination-controls">
            <div class="incident-items-per-page-selector">
              <label for="itemsPerPage">Items per page:</label>
              <select id="itemsPerPage" v-model="incidentsPerPage" @change="changePageSize">
                <option value="10">10</option>
                <option value="20">20</option>
                <option value="50">50</option>
                <option value="100">100</option>
              </select>
            </div>
            
            <div class="incident-pagination-buttons">
              <button 
                class="incident-pagination-btn"
                @click="changePage(1)" 
                :disabled="currentPage === 1"
                title="First Page"
              >
                <i class="fas fa-angle-double-left"></i>
              </button>
              <button 
                class="incident-pagination-btn"
                @click="changePage(currentPage - 1)" 
                :disabled="currentPage === 1"
                title="Previous Page"
              >
                <i class="fas fa-angle-left"></i>
              </button>
              
              <button 
                v-for="page in pageNumbers" 
                :key="page"
                class="incident-pagination-btn"
                :class="{ 'active': currentPage === page }"
                @click="changePage(page)"
              >
                {{ page }}
              </button>
              
              <button 
                class="incident-pagination-btn"
                @click="changePage(currentPage + 1)" 
                :disabled="currentPage === totalPages"
                title="Next Page"
              >
                <i class="fas fa-angle-right"></i>
              </button>
              <button 
                class="incident-pagination-btn"
                @click="changePage(totalPages)" 
                :disabled="currentPage === totalPages"
                title="Last Page"
              >
                <i class="fas fa-angle-double-right"></i>
              </button>
            </div>
          </div>
        </div>
      </div>

      <!-- No Incidents Message -->
      <div v-if="!isLoadingIncidents && incidents.length === 0" class="incident-no-incidents-message">
        <div class="incident-no-data-container">
          <i class="fas fa-exclamation-triangle incident-no-data-icon"></i>
          <h3>No Incidents Found</h3>
          <p v-if="hasActiveFilters">
            No incidents match your current filters. Try adjusting your search criteria.
          </p>
          <p v-else>
            No incidents are available at the moment.
          </p>
          <button v-if="hasActiveFilters" @click="clearAllFilters" class="incident-clear-filters-btn">
            Clear All Filters
          </button>
        </div>
      </div>
    </div>
    
    <!-- Modal for Solve/Reject -->
    <div v-if="showModal && modalAction !== 'assign'" class="incident-modal-overlay" @click="closeModal">
      <div class="incident-modal-container" @click.stop>
        <button class="incident-modal-close-btn" @click="closeModal">✕</button>
        <div class="incident-modal-content">
          <div v-if="modalAction === 'solve'" class="incident-solve-container">
            <div class="incident-solve-icon">🔄</div>
            <h3 class="incident-modal-title incident-solve">Forwarded to Risk</h3>
            <p class="incident-modal-subtitle">You will be directed to the Risk module</p>
            <div class="incident-modal-footer">
              <button @click="confirmSolve" class="incident-modal-btn incident-confirm-btn">Confirm Forward</button>
              <button @click="closeModal" class="incident-modal-btn incident-cancel-btn">Cancel</button>
            </div>
          </div>
          
          <div v-else-if="modalAction === 'reject'" class="incident-rejected-container">
            <div class="incident-rejected-icon">✕</div>
            <h3 class="incident-modal-title incident-rejected">REJECTED</h3>
            <div class="incident-modal-footer">
              <button @click="confirmReject" class="incident-modal-btn incident-reject-btn">Confirm Reject</button>
              <button @click="closeModal" class="incident-modal-btn incident-cancel-btn">Cancel</button>
            </div>
          </div>

          <div v-else-if="modalAction === 'close'" class="incident-rejected-container">
            <div class="incident-rejected-icon">✕</div>
            <h3 class="incident-modal-title incident-rejected">CLOSED</h3>
            <div class="incident-modal-footer">
              <button @click="confirmClose" class="incident-modal-btn incident-reject-btn">Confirm Close</button>
              <button @click="closeModal" class="incident-modal-btn incident-cancel-btn">Cancel</button>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Assignment Workflow Section -->
    <div v-if="showAssignmentWorkflow" class="incident-assignment-workflow-section">
      <div class="incident-assignment-header">
        <button class="incident-back-btn" @click="closeAssignmentWorkflow">
          <i class="fas fa-arrow-left"></i> Back to Incidents
        </button>
      </div>
      <div class="assignment-body">
        <div class="incident-summary">
          <h3>{{ selectedIncident.IncidentTitle || 'Incident #' + selectedIncident.IncidentId }}</h3>
          <div class="incident-details">
            <p><strong>ID:</strong> {{ selectedIncident.IncidentId }}</p>
            <p><strong>Category:</strong> {{ selectedIncident.RiskCategory }}</p>
            <p><strong>Priority:</strong> {{ selectedIncident.RiskPriority }}</p>
            <p><strong>Origin:</strong> {{ selectedIncident.Origin }}</p>
          </div>
        </div>

        <!-- User Selection -->
        <div class="incident-user-selection">
          <h3>Assignment Details</h3>
          <div class="incident-user-form">
              <div class="incident-form-group">
                <label for="assigner">Assigner:</label>
                <div class="incident-current-user-display">
                  <span class="current-user-name">{{ currentUserName || 'Loading...' }}</span>
                  
                </div>
              </div>
              
              <div class="incident-form-group">
                <label for="reviewer">Reviewer:</label>
                <select v-model="selectedReviewer" id="reviewer" class="incident-assign-select" required>
                  <option value="">Select Reviewer</option>
                  <option v-for="user in availableUsers" :key="user.id" :value="user.id">
                    {{ user.name }} ({{ user.role }})
                  </option>
                </select>
            </div>
          </div>
        </div>
        
        <!-- Mitigation Workflow -->
        <div class="incident-mitigation-workflow">
          <h3>Mitigation Steps</h3>
          <!-- Existing Mitigation Steps -->
          <div v-if="mitigationSteps.length" class="incident-workflow-timeline">
            <div v-for="(step, index) in mitigationSteps" :key="index" class="incident-workflow-step">
              <div class="incident-step-number">{{ index + 1 }}</div>
              <div class="incident-step-content">
                <textarea 
                  v-model="step.description" 
                  class="incident-mitigation-textarea"
                  placeholder="Enter mitigation step description"
                ></textarea>
                <div class="incident-step-actions">
                  <button @click="removeMitigationStep(index)" class="incident-remove-step-btn">
                    <i class="fas fa-trash"></i> Remove
                  </button>
                </div>
              </div>
            </div>
          </div>
          <div v-else class="incident-no-mitigations">
            <p>No mitigation steps found for this incident. Add steps below.</p>
          </div>
          
          <!-- Add New Mitigation Step -->
          <div class="incident-add-mitigation">
            <textarea 
              v-model="newMitigationStep" 
              class="incident-mitigation-textarea"
              placeholder="Enter mitigation step(s). Use commas to separate multiple steps (e.g., 'Step 1, Step 2, Step 3')"
            ></textarea>
            <button @click="addMitigationStep" class="incident-add-step-btn" :disabled="!newMitigationStep.trim()">
              <i class="fas fa-plus"></i> Add Mitigation Step
            </button>
          </div>
          
          <!-- Due Date Input -->
          <div class="incident-due-date-section">
            <h4>Due Date for Mitigation Completion</h4>
            <input 
              type="date" 
              v-model="mitigationDueDate" 
              class="incident-due-date-input" 
              :min="getTodayDate()"
            />
          </div>

          <!-- Assignment Notes -->
          <div class="incident-assignment-notes-section">
            <h4>Assignment Notes (Optional)</h4>
                <textarea 
                  v-model="assignmentNotes" 
              class="incident-assignment-notes-textarea"
                  placeholder="Add any specific instructions or notes for the assignees..."
                  rows="3"
                ></textarea>
            </div>
            
          <!-- Submit Section -->
          <div class="incident-assignment-actions">
              <button 
              @click="confirmAssignmentWorkflow" 
              class="incident-submit-assignment-btn"
              :disabled="!selectedReviewer || mitigationSteps.length === 0 || !mitigationDueDate"
              >
              <i class="fas fa-user-plus"></i> Assign Incident with Mitigations
              </button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import axios from 'axios';
import { API_ENDPOINTS } from '../../config/api.js';
import './Incident.css';
import { PopupService } from '@/modules/popup';
import { AccessUtils, SessionUtils } from '@/utils/accessUtils';
import DynamicSearchBar from '@/components/Dynamicalsearch.vue';

export default {
  name: 'IncidentManagement',
  components: {
    DynamicSearchBar
  },
  data() {
    return {
      incidents: [], // Always initialize as empty array
      searchQuery: '',
      sortField: '',
      sortOrder: 'asc',
      searchTimeout: null,
      isLoadingIncidents: false,
      lastFetchTime: null, // Cache timestamp
      cacheTimeout: 300000, // 5 minutes cache (increased to prevent timeouts)
      currentPage: 1,
      incidentsPerPage: 20,
      totalIncidents: 0,
      hasMoreData: false,
      showModal: false,
      modalAction: '', // 'solve', 'reject', or 'assign'
      selectedIncident: null,
      exportFormat: 'xlsx',
      isExporting: false,
      // Assignment related data
      selectedAssigner: '',
      selectedReviewer: '',
      assignmentNotes: '',
      availableUsers: [],
      // Current user data
      currentUser: null,
      currentUserName: '',
      // Assignment workflow data
      showAssignmentWorkflow: false,
      mitigationSteps: [],
      newMitigationStep: '',
      mitigationDueDate: '',
      // Dropdown state
      dropdownOpenFor: null,
      frameworks: [],
      policies: [],
      subpolicies: [],
      priorities: ['Critical', 'High', 'Medium', 'Low'],
      businessUnits: [],
      businessCategories: [],
      selectedFramework: '',
      selectedPolicy: '',
      selectedSubPolicy: '',
      selectedPriority: '',
      selectedBusinessUnit: '',
      selectedBusinessCategory: '',
    }
  },
  computed: {
    totalPages() {
      return Math.ceil(this.totalIncidents / this.incidentsPerPage);
    },
    pageNumbers() {
      const pages = [];
      // Show max 5 page numbers
      let startPage = Math.max(1, this.currentPage - 2);
      let endPage = Math.min(this.totalPages, startPage + 4);
      
      // Adjust if we're near the end
      if (endPage - startPage < 4 && this.totalPages > 5) {
        startPage = Math.max(1, endPage - 4);
      }
      
      for (let i = startPage; i <= endPage; i++) {
        pages.push(i);
      }
      
      return pages;
    },
    hasActiveFilters() {
      return this.selectedFramework || this.selectedPolicy || this.selectedSubPolicy || this.selectedPriority || this.selectedBusinessUnit || this.selectedBusinessCategory || this.searchQuery.trim();
    },
    filteredIncidents() {
      // Return incidents array if no filters are applied, otherwise return filtered results
      // For now, just return the incidents array since filtering is handled by the backend
      return this.incidents || [];
    }
  },
  watch: {
    incidents: {
      handler(newIncidents) {
        console.log('Incidents array updated. Current statuses:', 
          newIncidents.slice(0, 5).map(inc => ({ id: inc.IncidentId, status: inc.Status }))
        );
        console.log('Total incidents in array:', newIncidents.length);
        console.log('All incident IDs:', newIncidents.map(inc => inc.IncidentId));
      },
      deep: true
    }
  },
  mounted() {
    console.log('Incident component mounted - fetching incidents from database...');
    this.loadCurrentUser();
    // Only fetch incidents initially, defer user fetching until needed
    this.fetchIncidents();
    this.fetchFrameworks();
    this.fetchBusinessUnits();
    this.fetchBusinessCategories();
    
    // Ensure the main document scrolls to see all checklist data
    document.documentElement.style.overflow = 'auto';
    document.body.style.overflow = 'auto';
    
    // Add resize event listener to handle responsive behavior
    window.addEventListener('resize', this.handleResize);
    
    // Add click event listener to close dropdowns when clicking outside
    document.addEventListener('click', this.closeAllDropdowns);
  },
  beforeUnmount() {
    // Clean up event listeners
    window.removeEventListener('resize', this.handleResize);
    document.removeEventListener('click', this.closeAllDropdowns);
        },
    methods: {
      // Dropdown methods
      toggleActionDropdown(incidentId) {
        console.log('Toggle dropdown for incident:', incidentId);
        console.log('Current dropdownOpenFor:', this.dropdownOpenFor);
        
        if (this.dropdownOpenFor === incidentId) {
          this.dropdownOpenFor = null;
        } else {
          this.dropdownOpenFor = incidentId;
        }
        
        console.log('New dropdownOpenFor:', this.dropdownOpenFor);
      },
      closeAllDropdowns(event) {
        // Only close if clicking outside the dropdown
        if (event && event.target) {
          const isDropdownClick = event.target.closest('.action-dropdown-container');
          if (isDropdownClick) {
            return; // Don't close if clicking inside dropdown
          }
        }
        
        console.log('Closing all dropdowns');
        this.dropdownOpenFor = null;
      },
      handleDropdownAction(action, incident) {
        console.log('Dropdown action:', action, 'for incident:', incident.IncidentId);
        
        switch(action) {
          case 'assign':
            this.openAssignModal(incident);
            break;
          case 'escalate':
            PopupService.confirm(
              `Are you sure you want to escalate Incident #${incident.IncidentId} to Risk? This will forward the incident to the Risk module for further evaluation and mitigation.`,
              'Escalate to Risk',
              () => this.confirmSolve(incident)
            );
            break;
          case 'close':
            PopupService.confirm(
              `Are you sure you want to close Incident #${incident.IncidentId}? This action cannot be undone.`,
              'Close Incident',
              () => this.confirmClose(incident)
            );
            break;
        }
      },
      openSolveModal(incident) {
      this.selectedIncident = incident;
      this.modalAction = 'solve';
      this.showModal = true;
    },
    openRejectModal(incident) {
      this.selectedIncident = incident;
      this.modalAction = 'reject';
      this.showModal = true;
    },
    openAssignModal(incident) {
      this.selectedIncident = incident;
      this.showAssignmentWorkflow = true;
      // Reset assignment form
      this.selectedReviewer = '';
      this.assignmentNotes = '';
      this.newMitigationStep = '';
      this.mitigationDueDate = '';
      
      // Load existing mitigation steps from the incident's Mitigation field
      console.log('Selected incident:', incident);
      console.log('Incident Mitigation field:', incident.Mitigation);
      this.loadExistingMitigations(incident);
      
      // Lazy load users only when needed
      if (this.availableUsers.length === 0) {
        this.fetchUsers();
      }
    },
    openCloseModal(incident) {
      this.selectedIncident = incident;
      this.modalAction = 'close';
      this.showModal = true;
    },
    closeModal() {
      this.showModal = false;
      this.selectedIncident = null;
      // Reset assignment form data
      this.selectedReviewer = '';
      this.assignmentNotes = '';
    },
    closeAssignmentWorkflow() {
      this.showAssignmentWorkflow = false;
      this.selectedIncident = null;
      // Reset assignment form data
      this.selectedReviewer = '';
      this.assignmentNotes = '';
      this.mitigationSteps = [];
      this.newMitigationStep = '';
      this.mitigationDueDate = '';
    },
    addMitigationStep() {
      if (!this.newMitigationStep.trim()) return;
      
      // Check if the user entered multiple steps separated by commas
      const steps = this.newMitigationStep.split(',').filter(step => step.trim());
      
      if (steps.length > 1) {
        // Multiple comma-separated steps
        steps.forEach(step => {
          this.mitigationSteps.push({
            description: step.trim(),
            status: 'Not Started'
          });
        });
      } else {
        // Single step
        this.mitigationSteps.push({
          description: this.newMitigationStep.trim(),
          status: 'Not Started'
        });
      }
      
      this.newMitigationStep = '';
    },
    removeMitigationStep(index) {
      this.mitigationSteps.splice(index, 1);
    },
    getTodayDate() {
      const today = new Date();
      const year = today.getFullYear();
      const month = String(today.getMonth() + 1).padStart(2, '0');
      const day = String(today.getDate()).padStart(2, '0');
      return `${year}-${month}-${day}`;
    },
    loadExistingMitigations(incident) {
      // Initialize with empty array
      this.mitigationSteps = [];
      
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
            let steps = [];
            
            // First try splitting by newlines
            const lineSteps = mitigationData.split('\n').filter(step => step.trim());
            
            if (lineSteps.length > 1) {
              // Multiple lines found, use line separation
              steps = lineSteps;
            } else {
              // Single line or no newlines, try splitting by commas
              const commaSteps = mitigationData.split(',').filter(step => step.trim());
              if (commaSteps.length > 1) {
                // Multiple comma-separated items found
                steps = commaSteps;
              } else {
                // Single step
                steps = [mitigationData];
              }
            }
            
            this.mitigationSteps = steps.map((step) => ({
              description: step.trim(),
              status: 'Not Started'
            }));
          } else if (Array.isArray(mitigationData)) {
            // Array format
            this.mitigationSteps = mitigationData.map(item => ({
              description: typeof item === 'string' ? item : (item.description || item.title || 'Mitigation step'),
              status: item.status || 'Not Started'
            }));
          } else if (typeof mitigationData === 'object') {
            // Object format (like {"1": "Step 1", "2": "Step 2"})
            this.mitigationSteps = Object.values(mitigationData).map(step => ({
              description: typeof step === 'string' ? step : (step.description || step.title || 'Mitigation step'),
              status: step.status || 'Not Started'
            }));
          }
          
          console.log('Loaded existing mitigation steps:', this.mitigationSteps);
        } catch (error) {
          console.error('Error parsing mitigation data:', error);
          // Fallback: treat as plain text
          this.mitigationSteps = [{
            description: incident.Mitigation,
            status: 'Not Started'
          }];
        }
      }
      
      // If no mitigation steps were loaded, start with empty array
      if (this.mitigationSteps.length === 0) {
        console.log('No existing mitigation steps found');
      }
    },
    confirmAssignmentWorkflow() {
      // Validate reviewer selection
      if (!this.selectedReviewer) {
        PopupService.warning('Please select a reviewer');
        return;
      }

      // Auto-set current user as assigner
      const currentUserId = this.currentUser?.user_id;
      if (!currentUserId) {
        PopupService.error('Unable to identify current user. Please refresh and try again.');
        return;
      }

      // Check if current user is trying to assign to themselves as reviewer
      if (currentUserId === this.selectedReviewer.toString()) {
        PopupService.warning('You cannot assign yourself as both assigner and reviewer');
        return;
      }

      if (this.mitigationSteps.length === 0) {
        PopupService.warning('Please add at least one mitigation step');
        return;
      }

      if (!this.mitigationDueDate) {
        PopupService.warning('Please select a due date');
        return;
      }

      // Safety check for selectedIncident
      if (!this.selectedIncident || !this.selectedIncident.IncidentId) {
        console.error('No incident selected for assignment');
        PopupService.error('No incident selected for assignment. Please try again.');
        return;
      }

      console.log('Assigning incident:', this.selectedIncident.IncidentId);

      // Safety check for availableUsers array
      if (!this.availableUsers || !Array.isArray(this.availableUsers)) {
        console.error('Available users not loaded');
        PopupService.error('User data not loaded. Please refresh the page and try again.');
        return;
      }

      // Find reviewer details - assigner is automatically the current user
      const reviewer = this.availableUsers.find(user => user.id === this.selectedReviewer);
      
      // Safety check for reviewer
      if (!reviewer) {
        console.error('Selected reviewer not found in available users');
        PopupService.error('Selected reviewer not found. Please try again.');
        return;
      }

      // Convert mitigations to the expected JSON format
      const mitigationsJson = {};
      this.mitigationSteps.forEach((step, index) => {
        mitigationsJson[index + 1] = step.description;
      });

      // Update incident with assignment details and mitigations
      axios.put(API_ENDPOINTS.INCIDENT_ASSIGN(this.selectedIncident.IncidentId), {
        status: 'Assigned',
        assigner_id: currentUserId,
        assigner_name: this.currentUserName,
        reviewer_id: this.selectedReviewer,
        reviewer_name: reviewer.name,
        assignment_notes: this.assignmentNotes,
        assigned_date: new Date().toISOString(),
        mitigations: mitigationsJson,
        due_date: this.mitigationDueDate
      })
      .then(response => {
        console.log('Incident assigned successfully - API response:', response.data);
        
        // Immediately update the local incident object for instant UI feedback
        if (this.incidents && Array.isArray(this.incidents)) {
          const incident = this.incidents.find(inc => inc.IncidentId === this.selectedIncident.IncidentId);
          if (incident) {
            incident.Status = 'Assigned';
            incident.AssignerId = currentUserId;
            incident.ReviewerId = this.selectedReviewer;
            console.log('Updated local incident status to Assigned');
          }
        }
        
        // Update filtered incidents as well
        if (this.filteredIncidents && Array.isArray(this.filteredIncidents)) {
          const filteredIncident = this.filteredIncidents.find(inc => inc.IncidentId === this.selectedIncident.IncidentId);
          if (filteredIncident) {
            filteredIncident.Status = 'Assigned';
            filteredIncident.AssignerId = currentUserId;
            filteredIncident.ReviewerId = this.selectedReviewer;
          }
        }
        
        // Refresh incidents list after assignment for data consistency
        this.fetchIncidents();
        
        // Show success message and close workflow
        PopupService.success('Incident assigned successfully with mitigation steps!');
        this.closeAssignmentWorkflow();
      })
      .catch(error => {
        console.error('Error assigning incident:', error);
        
        // Check if this is an access denied error first
        if (!AccessUtils.handleApiError(error, 'assign incidents')) {
          // Only show generic error if it's not an access denied error
          PopupService.error('Failed to assign incident. Please try again.');
        }
      });
    },
    confirmSolve(incident) {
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
          PopupService.success(`Incident #${incident.IncidentId} has been successfully escalated to Risk Management for further evaluation and mitigation.`, 'Escalated to Risk');
          
          // Immediately update the local incident object for instant UI feedback
          if (this.incidents && Array.isArray(this.incidents)) {
            const localIncident = this.incidents.find(inc => inc.IncidentId === incident.IncidentId);
            if (localIncident) {
              localIncident.Status = 'Scheduled';
              console.log('Updated local incident status to Scheduled');
            }
          }
          
          // Update filtered incidents as well
          if (this.filteredIncidents && Array.isArray(this.filteredIncidents)) {
            const filteredIncident = this.filteredIncidents.find(inc => inc.IncidentId === incident.IncidentId);
            if (filteredIncident) {
              filteredIncident.Status = 'Scheduled';
            }
          }
          
          // Close the modal immediately
          this.closeModal();
          
          // Refresh incidents list after status update for data consistency
          this.fetchIncidents();
        } else {
          // Handle unsuccessful response
          console.error('API returned unsuccessful response:', response.data);
          PopupService.error(response.data.message || 'Failed to escalate incident. Please try again.');
        }
      })
      .catch(error => {
        console.error('Error updating incident status:', error);
        console.error('Error details:', error.response);
        console.error('Error message:', error.message);
        
        // Check if this is an access denied error first
        if (!AccessUtils.handleApiError(error, 'escalate incidents')) {
          // Only show generic error if it's not an access denied error
          PopupService.error('Failed to escalate incident. Please try again.');
        }
      });
    },
    confirmReject() {
      console.log('Rejecting incident:', this.selectedIncident.IncidentId);
      
      // Update incident status to "Rejected"
      axios.put(API_ENDPOINTS.INCIDENT_STATUS(this.selectedIncident.IncidentId), {
        status: 'Rejected',
        rejection_source: 'INCIDENT'
      })
      .then(response => {
        console.log('Incident rejected - API response:', response.data);
        
        // Check if the response indicates success
        if (response.data.success) {
          // Show success message
          PopupService.success(`Incident #${this.selectedIncident.IncidentId} rejected successfully!`, 'Incident Rejected');
          
          // Immediately update the local incident object for instant UI feedback
          if (this.incidents && Array.isArray(this.incidents)) {
            const localIncident = this.incidents.find(inc => inc.IncidentId === this.selectedIncident.IncidentId);
            if (localIncident) {
              localIncident.Status = 'Rejected';
              localIncident.RejectionSource = 'INCIDENT';
              console.log('Updated local incident status to Rejected');
            }
          }
          
          // Update filtered incidents as well
          if (this.filteredIncidents && Array.isArray(this.filteredIncidents)) {
            const filteredIncident = this.filteredIncidents.find(inc => inc.IncidentId === this.selectedIncident.IncidentId);
            if (filteredIncident) {
              filteredIncident.Status = 'Rejected';
              filteredIncident.RejectionSource = 'INCIDENT';
            }
          }
          
          // Close the modal immediately
          this.closeModal();
          
          // Refresh incidents list after status update for data consistency
          this.fetchIncidents();
        } else {
          // Handle unsuccessful response
          console.error('API returned unsuccessful response:', response.data);
          PopupService.error(response.data.message || 'Failed to reject incident. Please try again.');
        }
      })
      .catch(error => {
        console.error('Error updating incident status:', error);
        console.error('Error details:', error.response);
        console.error('Error message:', error.message);
        
        // Check if this is an access denied error first
        if (!AccessUtils.handleApiError(error, 'reject incidents')) {
          // Only show generic error if it's not an access denied error
          PopupService.error('Failed to reject incident. Please try again.');
        }
      });
    },
    confirmClose(incident) {
      console.log('Closing incident:', incident.IncidentId);
      // Update incident status to "Closed"
      axios.put(API_ENDPOINTS.INCIDENT_STATUS(incident.IncidentId), {
        status: 'Closed'
      })
      .then(response => {
        console.log('Incident closed - API response:', response.data);
        
        // Check if the response indicates success
        if (response.data.success) {
          // Show success message
          PopupService.success(`Incident #${incident.IncidentId} closed successfully!`, 'Incident Closed');
          
          // Immediately update the local incident object for instant UI feedback
          if (this.incidents && Array.isArray(this.incidents)) {
            const localIncident = this.incidents.find(inc => inc.IncidentId === incident.IncidentId);
            if (localIncident) {
              localIncident.Status = 'Closed';
              console.log('Updated local incident status to Closed');
            }
          }
          
          // Update filtered incidents as well
          if (this.filteredIncidents && Array.isArray(this.filteredIncidents)) {
            const filteredIncident = this.filteredIncidents.find(inc => inc.IncidentId === incident.IncidentId);
            if (filteredIncident) {
              filteredIncident.Status = 'Closed';
            }
          }
          
          // Close the modal immediately
          this.closeModal();
          
          // Refresh incidents list after status update for data consistency
          this.fetchIncidents();
        } else {
          // Handle unsuccessful response
          console.error('API returned unsuccessful response:', response.data);
          PopupService.error(response.data.message || 'Failed to close incident. Please try again.');
        }
      })
      .catch(error => {
        console.error('Error updating incident status:', error);
        console.error('Error details:', error.response);
        console.error('Error message:', error.message);
        
        if (!AccessUtils.handleApiError(error, 'close incidents')) {
          PopupService.error('Failed to close incident. Please try again.');
        }
      });
    },
    confirmAssign() {
      // Validate reviewer selection
      if (!this.selectedReviewer) {
        PopupService.warning('Please select a reviewer');
        return;
      }

      // Auto-set current user as assigner
      const currentUserId = this.currentUser?.user_id;
      if (!currentUserId) {
        PopupService.error('Unable to identify current user. Please refresh and try again.');
        return;
      }

      // Check if current user is trying to assign to themselves as reviewer
      if (currentUserId === this.selectedReviewer.toString()) {
        PopupService.warning('You cannot assign yourself as both assigner and reviewer');
        return;
      }

      // Find reviewer details - assigner is automatically the current user
      const reviewer = this.availableUsers.find(user => user.id === this.selectedReviewer);

      // Update incident with assignment details
      axios.put(API_ENDPOINTS.INCIDENT_ASSIGN(this.selectedIncident.IncidentId), {
        status: 'Assigned',
        assigner_id: currentUserId,
        assigner_name: this.currentUserName,
        reviewer_id: this.selectedReviewer,
        reviewer_name: reviewer.name,
        assignment_notes: this.assignmentNotes,
        assigned_date: new Date().toISOString()
      })
      .then(response => {
        console.log('Incident assigned successfully:', response.data);
        // Refresh incidents list after assignment
        this.fetchIncidents();
        
        // Show success message and close modal
        setTimeout(() => {
          this.closeModal();
        }, 1500);
      })
      .catch(error => {
        console.error('Error assigning incident:', error);
        
        // Check if this is an access denied error first
        if (!AccessUtils.handleApiError(error, 'assign incidents')) {
          // Only show generic error if it's not an access denied error
          PopupService.error('Failed to assign incident. Please try again.');
        }
      });
    },
    getRiskCategoryClass(category) {
      if (!category) return '';
      const categoryLower = category.toLowerCase();
      if (categoryLower.includes('security')) return 'category-security';
      if (categoryLower.includes('compliance')) return 'category-compliance';
      if (categoryLower.includes('operational')) return 'category-operational';
      if (categoryLower.includes('financial')) return 'category-financial';
      if (categoryLower.includes('strategic')) return 'category-strategic';
      return 'category-other';
    },
    getIncidentCategoryClass(category) {
      if (!category) return '';
      const categoryLower = category.toLowerCase();
      if (categoryLower.includes('security')) return 'incident-category-security';
      if (categoryLower.includes('compliance')) return 'incident-category-compliance';
      if (categoryLower.includes('operational')) return 'incident-category-operational';
      if (categoryLower.includes('financial')) return 'incident-category-financial';
      if (categoryLower.includes('strategic')) return 'incident-category-strategic';
      if (categoryLower.includes('data breach')) return 'incident-category-data-breach';
      if (categoryLower.includes('system failure')) return 'incident-category-system-failure';
      if (categoryLower.includes('human error')) return 'incident-category-human-error';
      if (categoryLower.includes('malware')) return 'incident-category-malware';
      if (categoryLower.includes('phishing')) return 'incident-category-phishing';
      return 'incident-category-other';
    },
    getIncidentStatusClass(status) {
      if (!status) return 'status-open';
      const statusLower = status.toLowerCase();
      if (statusLower === 'open' || statusLower === '') return 'status-open';
      if (statusLower === 'assigned') return 'status-assigned';
      if (statusLower === 'approved') return 'status-approved';
      if (statusLower === 'active') return 'status-active';
      if (statusLower === 'under review' || statusLower === 'pending review') return 'status-pending';
      if (statusLower === 'completed') return 'status-completed';
      if (statusLower === 'closed') return 'status-closed';
      if (statusLower === 'scheduled') return 'status-scheduled';
      if (statusLower === 'rejected') return 'status-rejected';
      return 'status-default';
    },
    getStatusDisplayText(status) {
      if (!status || status.trim() === '') return 'Open';
      const statusLower = status.toLowerCase();
      if (statusLower === 'under review' || statusLower === 'pending review') return 'Pending Review';
      return status.charAt(0).toUpperCase() + status.slice(1).toLowerCase();
    },
    changePage(page) {
      if (page >= 1 && page <= this.totalPages && page !== this.currentPage) {
        this.currentPage = page;
        // Fetch new data for the selected page
        this.fetchIncidents();
        // Scroll to top of container when changing pages
        this.$nextTick(() => {
          const container = document.querySelector('.incident-list-wrapper');
          if (container) {
            container.scrollTop = 0;
            window.scrollTo({ top: container.offsetTop, behavior: 'smooth' });
          }
        });
      }
    },
    changePageSize() {
      // Reset to first page when changing page size
      this.currentPage = 1;
      // Fetch new data with new page size
      this.fetchIncidents();
    },
    getStatusClass(priority) {
      const priorityLower = priority?.toLowerCase() || '';
      if (priorityLower === 'high') return 'status-active';
      if (priorityLower === 'medium') return 'status-medium';
      if (priorityLower === 'low') return 'status-inactive';
      return 'status-default';
    },
    getOriginClass(origin) {
      const originType = origin?.toLowerCase() || '';
      if (originType.includes('manual')) return 'incident-origin-manual';
      if (originType.includes('audit')) return 'incident-origin-audit';
      if (originType.includes('siem')) return 'incident-origin-siem';
      return 'incident-origin-other';
    },
    async fetchIncidents() {
      try {
        this.isLoadingIncidents = true;
        
        // Debug authentication
        const token = localStorage.getItem('access_token');
        const userId = localStorage.getItem('user_id');
        console.log('🔐 Authentication debug:', {
          hasToken: !!token,
          tokenLength: token ? token.length : 0,
          userId: userId,
          isAuthenticated: localStorage.getItem('isAuthenticated')
        });
        
        // Build query parameters for backend search and sort
        const params = {};
        
        if (this.searchQuery.trim()) {
          params.search = this.searchQuery.trim();
          console.log('Adding search parameter:', params.search);
        }
        
        if (this.sortField) {
          params.sort_field = this.sortField;
          params.sort_order = this.sortOrder;
          console.log('Adding sort parameters:', params.sort_field, params.sort_order);
        }

        // Add filter parameters
        if (this.selectedFramework) {
          params.framework_id = this.selectedFramework;
          console.log('Adding framework filter:', this.selectedFramework);
        }
        if (this.selectedPolicy) {
          params.policy_id = this.selectedPolicy;
          console.log('Adding policy filter:', this.selectedPolicy);
        }
        if (this.selectedSubPolicy) {
          params.subpolicy_id = this.selectedSubPolicy;
          console.log('Adding subpolicy filter:', this.selectedSubPolicy);
        }
        if (this.selectedPriority) {
          params.priority = this.selectedPriority;
          console.log('Adding priority filter:', this.selectedPriority);
        }
        if (this.selectedBusinessUnit) {
          params.business_unit = this.selectedBusinessUnit;
          console.log('Adding business unit filter:', this.selectedBusinessUnit);
        }
        if (this.selectedBusinessCategory) {
          params.business_category = this.selectedBusinessCategory;
          console.log('Adding business category filter:', this.selectedBusinessCategory);
        }
        
        console.log('Fetching incidents with params:', params);
        console.log('API URL:', API_ENDPOINTS.INCIDENT_INCIDENTS);
        
        // Add pagination parameters
        params.limit = this.incidentsPerPage;
        params.offset = (this.currentPage - 1) * this.incidentsPerPage;
        
        const response = await axios.get(API_ENDPOINTS.INCIDENT_INCIDENTS, { params });
        
        console.log('Response received:', response);
        console.log('Response data:', response.data);
        console.log('Response data type:', typeof response.data);
        console.log('Response data is array:', Array.isArray(response.data));
        
        // Handle paginated response
        if (response.data.incidents) {
          // Paginated response
          this.incidents = response.data.incidents || [];
          this.totalIncidents = response.data.total_count || 0;
          this.hasMoreData = response.data.has_more || false;
          console.log('Paginated response - Incidents:', this.incidents.length, 'Total:', this.totalIncidents);
        } else {
          // Non-paginated response (fallback)
          this.incidents = Array.isArray(response.data) ? response.data : [];
          this.totalIncidents = this.incidents.length;
          this.hasMoreData = false;
          console.log('Non-paginated response - Incidents:', this.incidents.length);
        }
        console.log('Fetched incidents:', this.incidents.length);
        console.log('Final incidents array:', this.incidents);
        console.log('Sample incident statuses:', this.incidents.slice(0, 3).map(inc => ({ id: inc.IncidentId, status: inc.Status })));
        
        // Debug: Show all unique status values
        const uniqueStatuses = [...new Set(this.incidents.map(inc => inc.Status).filter(status => status))];
        console.log('All unique status values found:', uniqueStatuses);
        
        // Force re-render after data is loaded to ensure proper layout
        this.$nextTick(() => {
          this.handleResize();
        });
      } catch (error) {
        console.error('Failed to fetch incidents:', error);
        console.error('Error details:', error.response);
        console.error('Error message:', error.message);
        console.error('Error code:', error.code);
        console.error('Error config:', error.config);
        
        // Check if this is an access denied error first
        if (!AccessUtils.handleApiError(error, 'view incidents')) {
          // Only show generic error if it's not an access denied error
          let errorMessage = 'Failed to load incidents. ';
          
          if (error.code === 'ECONNABORTED') {
            errorMessage += 'Request timed out. Please try again.';
          } else if (error.code === 'ERR_NETWORK') {
            errorMessage += 'Network error. Please check your connection.';
          } else if (error.response && error.response.status) {
            errorMessage += `Server error (${error.response.status}). Please try again.`;
          } else {
            errorMessage += 'Please try again.';
          }
          
          PopupService.error(errorMessage);
        }
      } finally {
        this.isLoadingIncidents = false;
      }
    },
    async fetchUsers() {
      try {
        const response = await axios.get(API_ENDPOINTS.INCIDENTS_USERS);
        // Map the API response to match the expected frontend structure
        this.availableUsers = response.data.map(user => ({
          id: user.UserId,
          name: user.UserName,
          role: user.role
        }));
        console.log('Fetched users:', this.availableUsers);
      } catch (error) {
        console.error('Failed to fetch users:', error);
        
        // Check if this is an access denied error first
        if (!AccessUtils.handleApiError(error, 'view users')) {
          // Only show generic error if it's not an access denied error
          PopupService.error('Failed to load users. Please try again.');
        }
        
        // Keep empty array if fetch fails
        this.availableUsers = [];
      }
    },
    async fetchFrameworks() {
      try {
        const response = await axios.get(API_ENDPOINTS.COMPLIANCE_ALL_POLICIES_FRAMEWORKS);
        if (response.data && Array.isArray(response.data)) {
          this.frameworks = response.data;
        } else {
          this.frameworks = [];
        }
        console.log('Fetched frameworks:', this.frameworks);
      } catch (error) {
        console.error('Error fetching frameworks:', error);
        this.frameworks = [];
      }
    },
    async fetchBusinessUnits() {
      try {
        const response = await axios.get(API_ENDPOINTS.BUSINESS_UNITS);
        if (response.data && Array.isArray(response.data)) {
          this.businessUnits = response.data;
        } else {
          this.businessUnits = [];
        }
        console.log('Fetched business units:', this.businessUnits);
      } catch (error) {
        console.error('Error fetching business units:', error);
        this.businessUnits = [];
      }
    },
    async fetchBusinessCategories() {
      try {
        const response = await axios.get(API_ENDPOINTS.CATEGORIES);
        if (response.data && Array.isArray(response.data)) {
          this.businessCategories = response.data;
        } else {
          this.businessCategories = [];
        }
        console.log('Fetched business categories:', this.businessCategories);
      } catch (error) {
        console.error('Error fetching business categories:', error);
        this.businessCategories = [];
      }
    },
    async fetchPolicies() {
      try {
        if (!this.selectedFramework) {
          this.policies = [];
          return;
        }
        
        const response = await axios.get(API_ENDPOINTS.COMPLIANCE_ALL_POLICIES_POLICIES, {
          params: { 
            framework_id: this.selectedFramework
          }
        });
        
        if (response.data && Array.isArray(response.data)) {
          this.policies = response.data;
        } else {
          this.policies = [];
        }
        console.log('Fetched policies for framework:', this.selectedFramework, this.policies);
      } catch (error) {
        console.error('Error fetching policies:', error);
        this.policies = [];
      }
    },
    async fetchSubPolicies() {
      try {
        if (!this.selectedPolicy) {
          this.subpolicies = [];
          return;
        }
        
        const response = await axios.get(API_ENDPOINTS.COMPLIANCE_ALL_POLICIES_SUBPOLICIES, {
          params: { 
            policy_id: this.selectedPolicy
          }
        });
        
        if (response.data && Array.isArray(response.data)) {
          this.subpolicies = response.data;
        } else {
          this.subpolicies = [];
        }
        console.log('Fetched subpolicies for policy:', this.selectedPolicy, this.subpolicies);
      } catch (error) {
        console.error('Error fetching subpolicies:', error);
        this.subpolicies = [];
      }
    },
    filterIncidents() {
      console.log('filterIncidents called with searchQuery:', this.searchQuery);
      
      // Clear existing timeout
      if (this.searchTimeout) {
        clearTimeout(this.searchTimeout);
      }
      
      // Set new timeout for debounced search
      this.searchTimeout = setTimeout(() => {
        console.log('Debounce timeout reached, calling performSearch');
        this.performSearch();
      }, 500); // Increased to 500ms for better performance
    },
    
    performSearch() {
      console.log('performSearch called');
      // Reset to first page when searching
      this.currentPage = 1;
      // Perform backend search by refetching data
      this.fetchIncidents();
    },
    
    clearSearch() {
      console.log('Clear search clicked');
      this.searchQuery = '';
      // Clear any pending search timeout
      if (this.searchTimeout) {
        clearTimeout(this.searchTimeout);
        this.searchTimeout = null;
      }
      this.fetchIncidents();
    },
    setSortField(field) {
      // Toggle sort order if clicking the same field
      if (this.sortField === field) {
        this.toggleSortOrder();
      } else {
        this.sortField = field;
        // Default to ascending order when changing fields
        this.sortOrder = 'asc';
      }
      // Reset to first page when sorting
      this.currentPage = 1;
      // Refetch data with new sorting from backend
      this.fetchIncidents();
    },
    sortIncidents() {
      // Refetch data with sorting from backend
      this.fetchIncidents();
    },
    toggleSortOrder() {
      this.sortOrder = this.sortOrder === 'asc' ? 'desc' : 'asc';
      // Refetch data with new sort order from backend
      this.fetchIncidents();
    },
    handleResize() {
      // Update layout when window is resized
      const wrapper = document.querySelector('.incident-list-wrapper');
      if (wrapper) {
        wrapper.style.maxWidth = '100%';
      }
    },
    getPriorityClass(priority) {
      switch(priority?.toLowerCase()) {
        case 'high':
          return 'incident-priority-high';
        case 'medium':
          return 'incident-priority-medium';
        case 'low':
          return 'incident-priority-low';
        default:
          return '';
      }
    },
    formatDate(dateString) {
      if (!dateString) return '';
      
      const [year, month, day] = dateString.split('-');
      return `${month}/${day}/${year}`;
    },
    closeIncidentDetails() {
      this.selectedIncident = null;
      this.showIncidentDetails = false;
    },
    exportIncidents() {
      console.log('Exporting incidents...');
      this.isExporting = true;
      
      // Export current incidents (note: this will only export current page)
      // To export all incidents, we might need to make a separate API call
      const dataToExport = this.incidents;
      
      // Only send necessary fields to reduce payload size
      const trimmedData = dataToExport.map(incident => ({
        IncidentId: incident.IncidentId,
        IncidentTitle: incident.IncidentTitle,
        Date: incident.Date,
        RiskPriority: incident.RiskPriority,
        Origin: incident.Origin,
        Status: incident.Status
      }));
      
      axios.post(API_ENDPOINTS.INCIDENTS_EXPORT, {
        file_format: this.exportFormat,
        data: JSON.stringify(trimmedData),
        options: JSON.stringify({
          filters: {
            searchQuery: this.searchQuery,
            sortField: this.sortField,
            sortOrder: this.sortOrder
          }
        })
      })
      .then(response => {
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
              link.setAttribute('download', response.data.file_name || `incidents.${this.exportFormat}`);
              document.body.appendChild(link);
              link.click();
              document.body.removeChild(link);
              PopupService.success('Export completed successfully! File downloaded.');
            }
          } catch (downloadErr) {
            // Fallback to download if window.open fails
            const link = document.createElement('a');
            link.href = response.data.file_url;
            link.setAttribute('download', response.data.file_name || `incidents.${this.exportFormat}`);
            document.body.appendChild(link);
            link.click();
            document.body.removeChild(link);
            PopupService.success('Export completed successfully! File downloaded.');
            console.error(downloadErr);
          }
        }
        
        this.isExporting = false;
      })
      .catch(error => {
        console.error('Export failed:', error);
        
        // Check if this is an access denied error first
        if (!AccessUtils.handleApiError(error, 'export incidents')) {
          // Only show generic error if it's not an access denied error
          PopupService.error('Export failed. Please try again.');
        }
        
        this.isExporting = false;
      });
    },
    loadCurrentUser() {
      console.log('Loading current user for incident assignment...');
      try {
        // Get current user from session
        this.currentUser = SessionUtils.getUserSession();
        console.log('Current user session data:', this.currentUser);
        
        if (this.currentUser && this.currentUser.name) {
          this.currentUserName = this.currentUser.name;
          console.log('Set current user name to:', this.currentUserName);
        } else {
          console.warn('No current user name found in session, using fallback');
          this.currentUserName = 'Current User';
        }
      } catch (error) {
        console.error('Error loading current user:', error);
        this.currentUserName = 'Current User';
      }
    },
    async onFrameworkChange() {
      console.log('Framework changed to:', this.selectedFramework);
      this.selectedPolicy = '';
      this.selectedSubPolicy = '';
      this.policies = [];
      this.subpolicies = [];
      this.currentPage = 1; // Reset to first page
      
      if (this.selectedFramework) {
        await this.fetchPolicies();
      }
      this.fetchIncidents();
    },
    async onPolicyChange() {
      console.log('Policy changed to:', this.selectedPolicy);
      this.selectedSubPolicy = '';
      this.subpolicies = [];
      this.currentPage = 1; // Reset to first page
      
      if (this.selectedPolicy) {
        await this.fetchSubPolicies();
      }
      this.fetchIncidents();
    },
    onSubPolicyChange() {
      console.log('SubPolicy changed to:', this.selectedSubPolicy);
      this.currentPage = 1; // Reset to first page
      this.fetchIncidents();
    },
    onPriorityChange() {
      console.log('Priority changed to:', this.selectedPriority);
      this.currentPage = 1; // Reset to first page
      this.fetchIncidents();
    },
    onBusinessUnitChange() {
      console.log('Business Unit changed to:', this.selectedBusinessUnit);
      this.currentPage = 1; // Reset to first page
      this.fetchIncidents();
    },
    onBusinessCategoryChange() {
      console.log('Business Category changed to:', this.selectedBusinessCategory);
      this.currentPage = 1; // Reset to first page
      this.fetchIncidents();
    },
    clearAllFilters() {
      console.log('Clearing all filters');
      this.selectedFramework = '';
      this.selectedPolicy = '';
      this.selectedSubPolicy = '';
      this.selectedPriority = '';
      this.selectedBusinessUnit = '';
      this.selectedBusinessCategory = '';
      this.searchQuery = '';
      this.policies = [];
      this.subpolicies = [];
      this.currentPage = 1; // Reset to first page
      
      // Clear any pending search timeout
      if (this.searchTimeout) {
        clearTimeout(this.searchTimeout);
        this.searchTimeout = null;
      }
      
      this.fetchIncidents();
    },
  }
}
</script>

<style>
/* Add these styles to your existing CSS file or inline here */
.sort-indicator {
  margin-left: 5px;
  display: inline-block;
}

.checklist-header-row div {
  cursor: pointer;
  user-select: none;
  position: relative;
}

.checklist-header-row div:not(.incident-actions-header):hover {
  background-color: rgba(0, 0, 0, 0.05);
}

.checklist-header-row div.sorted {
  font-weight: bold;
  color: #3366cc;
}

.active-sort {
  background-color: #e0e7ff;
  color: #3366cc;
}

/* Header layout with export controls */
.incident-view-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.header-actions {
  display: flex;
  align-items: center;
  gap: 15px;
}

.export-controls {
  display: flex;
  align-items: center;
  gap: 10px;
}

.export-format-select {
  padding: 8px 12px;
  border: 1px solid #ccc;
  border-radius: 4px;
  background-color: white;
  font-size: 14px;
}

.export-btn {
  padding: 8px 15px;
  background-color: #4CAF50;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 14px;
  font-weight: 500;
  transition: background-color 0.2s;
}

.export-btn:hover {
  background-color: #45a049;
}

.export-btn:disabled {
  background-color: #cccccc;
  cursor: not-allowed;
}

/* Current user display styles */
.incident-current-user-display {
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

.incident-filter-controls {
  display: flex;
  gap: 10px;
  margin: 10px 0 20px 0;
}

.incident-clear-filters {
  margin: 10px 0;
}

.incident-clear-btn {
  padding: 8px 15px;
  background-color: #f44336;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 14px;
  font-weight: 500;
  transition: background-color 0.2s;
  display: flex;
  align-items: center;
  gap: 5px;
}

.incident-clear-btn:hover:not(:disabled) {
  background-color: #d32f2f;
}

.incident-clear-btn:disabled {
  background-color: #cccccc;
  cursor: not-allowed;
}

/* Risk Category styling */
.category-security {
  background-color: #ffebee;
  color: #c62828;
  padding: 2px 8px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 500;
}

.category-compliance {
  background-color: #e3f2fd;
  color: #1565c0;
  padding: 2px 8px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 500;
}

.category-operational {
  background-color: #fff3e0;
  color: #ef6c00;
  padding: 2px 8px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 500;
}

.category-financial {
  background-color: #e8f5e8;
  color: #2e7d32;
  padding: 2px 8px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 500;
}

.category-strategic {
  background-color: #f3e5f5;
  color: #7b1fa2;
  padding: 2px 8px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 500;
}

.category-other {
  background-color: #f5f5f5;
  color: #616161;
  padding: 2px 8px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 500;
}

/* Incident Category styling */
.incident-category-security {
  background-color: #ffebee;
  color: #c62828;
  padding: 2px 8px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 500;
}

.incident-category-compliance {
  background-color: #e3f2fd;
  color: #1565c0;
  padding: 2px 8px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 500;
}

.incident-category-operational {
  background-color: #fff3e0;
  color: #ef6c00;
  padding: 2px 8px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 500;
}

.incident-category-financial {
  background-color: #e8f5e8;
  color: #2e7d32;
  padding: 2px 8px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 500;
}

.incident-category-strategic {
  background-color: #f3e5f5;
  color: #7b1fa2;
  padding: 2px 8px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 500;
}

.incident-category-data-breach {
  background-color: #ffebee;
  color: #c62828;
  padding: 2px 8px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 500;
}

.incident-category-system-failure {
  background-color: #fff3e0;
  color: #ef6c00;
  padding: 2px 8px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 500;
}

.incident-category-human-error {
  background-color: #e3f2fd;
  color: #1565c0;
  padding: 2px 8px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 500;
}

.incident-category-malware {
  background-color: #ffebee;
  color: #c62828;
  padding: 2px 8px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 500;
}

.incident-category-phishing {
  background-color: #fff3e0;
  color: #ef6c00;
  padding: 2px 8px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 500;
}

.incident-category-other {
  background-color: #f5f5f5;
  color: #616161;
  padding: 2px 8px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 500;
}

/* Status styling */
.status-open {
  background-color: #e3f2fd;
  color: #1565c0;
  padding: 2px 8px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 500;
}

.status-assigned {
  background-color: #fff3e0;
  color: #ef6c00;
  padding: 2px 8px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 500;
}

.status-approved {
  background-color: #e8f5e8;
  color: #2e7d32;
  padding: 2px 8px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 500;
}

.status-active {
  background-color: #ffebee;
  color: #c62828;
  padding: 2px 8px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 500;
}

.status-pending {
  background-color: #fff8e1;
  color: #f57c00;
  padding: 2px 8px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 500;
}

.status-completed {
  background-color: #e8f5e8;
  color: #2e7d32;
  padding: 2px 8px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 500;
}

.status-closed {
  background-color: #f5f5f5;
  color: #616161;
  padding: 2px 8px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 500;
}

.status-scheduled {
  background-color: #f3e5f5;
  color: #7b1fa2;
  padding: 2px 8px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 500;
}

.status-rejected {
  background-color: #ffebee;
  color: #c62828;
  padding: 2px 8px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 500;
}

.status-default {
  background-color: #f5f5f5;
  color: #616161;
  padding: 2px 8px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 500;
}
</style>
