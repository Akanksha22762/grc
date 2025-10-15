<template>
  <div class="risk-instance-container">
    <!-- Add PopupModal component -->
    <PopupModal />
    <!-- Export Controls -->
    <div class="risk-instance-export-controls" style="display: flex; justify-content: flex-end; align-items: center; gap: 8px; margin-bottom: 16px;">
      <select v-model="selectedExportFormat" class="risk-instance-export-dropdown" style="min-width: 120px; height: 32px; border-radius: 8px; border: 1.5px solid #e2e8f0; font-size: 0.85rem; padding: 0 10px; background: #fff; color: #222;">
        <option value="" disabled>Select format</option>
        <option value="xlsx">Excel (.xlsx)</option>
        <option value="pdf">PDF (.pdf)</option>
        <option value="csv">CSV (.csv)</option>
        <option value="json">JSON (.json)</option>
        <option value="xml">XML (.xml)</option>
        <option value="txt">Text (.txt)</option>
      </select>
      <button @click="exportRiskInstances" :disabled="!selectedExportFormat" style="padding: 6px 16px; border-radius: 8px; border: none; font-size: 0.85rem; font-weight: 600; cursor: pointer; background: #4f6cff; color: #fff; transition: background 0.2s;">
        Export
      </button>
    </div>
    
    <div class="risk-instance-header-row">
      <h2 class="risk-instance-title">Risk Instances</h2>
    </div>
    
    <!-- Filters Section - Search bar on top, dropdowns below -->
    <div class="risk-instance-filters-section">
      <!-- Search bar row -->
      <div class="risk-instance-search-row">
        <Dynamicalsearch 
          v-model="searchQuery" 
          placeholder="Search risk instances..."
          @input="applyFilters"
        />
      </div>
      
      <!-- Dropdowns row -->
      <div class="risk-instance-dropdowns-row">
        <CustomDropdown
          :config="criticalityFilter"
          v-model="selectedCriticality"
          @change="applyFilters"
        />
        <CustomDropdown
          :config="statusFilter"
          v-model="selectedStatus"
          @change="applyFilters"
        />
        <CustomDropdown
          :config="categoryFilter"
          v-model="selectedCategory"
          @change="applyFilters"
        />
        <CustomDropdown
          :config="priorityFilter"
          v-model="selectedPriority"
          @change="applyFilters"
        />
        <CustomDropdown
          :config="departmentFilter"
          v-model="selectedDepartment"
          @change="applyFilters"
        />
        <CustomDropdown
          :config="businessUnitFilter"
          v-model="selectedBusinessUnit"
          @change="applyFilters"
        />
      </div>
    </div>
    
    <!-- Risk ID Dropdown for autofill -->
    <div class="risk-instance-riskid-row" style="margin-bottom: 16px; max-width: 300px;">
      <CustomDropdown
        :config="{ name: 'riskId', label: 'Risk ID', values: [{ value: '', label: 'Select Risk ID' }, ...uniqueRiskIds.map(id => ({ value: id, label: id }))], defaultValue: '' }"
        v-model="selectedRiskId"
        @change="handleRiskIdSelect"
      />
    </div>

    <!-- Criticality Legend -->
    <div class="risk-instance-legend">
      <div class="legend-title">Criticality Levels:</div>
      <div class="legend-items">
        <div class="legend-item criticality-critical">
          <div class="legend-color"></div>
          <span>Critical</span>
        </div>
        <div class="legend-item criticality-high">
          <div class="legend-color"></div>
          <span>High</span>
        </div>
        <div class="legend-item criticality-medium">
          <div class="legend-color"></div>
          <span>Medium</span>
        </div>
        <div class="legend-item criticality-low">
          <div class="legend-color"></div>
          <span>Low</span>
        </div>
      </div>
    </div>
    
    <!-- Dynamic Table -->
    <DynamicTable
      :title="''"
      :data="filteredInstances"
      :columns="tableColumns"
      :filters="[]"
      :show-checkbox="false"
      :show-actions="false"
      :show-pagination="true"
      :default-page-size="10"
      unique-key="RiskInstanceId"
      :get-row-class="getRowClass"
      @row-select="handleRowSelect"
      @row-click="handleRowClick"
    >
      <!-- Custom cell slots for badges and styling -->
      <template #cell-Origin>
        <span class="risk-instance-origin-badge">MANUAL</span>
      </template>
      
      <template #cell-RiskStatus="{ row }">
        <span>{{ row.RiskStatus || 'Open' }}</span>
      </template>
      

    </DynamicTable>
  </div>
</template>

<script>
import axios from 'axios'
import DynamicTable from '../DynamicTable.vue'
import Dynamicalsearch from '../Dynamicalsearch.vue'
import CustomDropdown from '../CustomDropdown.vue'
import { PopupModal } from '@/modules/popup'
import AccessUtils from '@/utils/accessUtils'
import '../Risk/RiskInstances.css'
import { API_ENDPOINTS } from '../../config/api.js'

export default {
  name: 'RiskInstances',
  components: {
    DynamicTable,
    Dynamicalsearch,
    CustomDropdown,
    PopupModal
  },
  data() {
    return {
      instances: [],
      selectedRiskId: '', // NEW: for Risk ID dropdown
      selectedCriticality: '',
      selectedStatus: '',
      selectedCategory: '',
      selectedPriority: '',
      selectedDepartment: '',
      selectedBusinessUnit: '',
      searchQuery: '',
      showAddForm: false,
      newInstance: {
        RiskId: null,
        RiskTitle: '',                    // Title
        RiskDescription: '',              // Description
        Criticality: '',                  // Criticality
        Category: '',                     // Category
        RiskLikelihood: '',               // Risk Likelihood
        RiskImpact: '',                   // Risk Impact
        RiskExposureRating: '',           // Risk Exposure Rating
        RiskPriority: '',                 // Risk Priority
        RiskResponseType: '',             // Response Type
        RiskStatus: 'Open',               // Risk Status
        BusinessImpact: '',               // Business Impact
        Origin: '',                       // Origin
        ComplianceId: null,               // Compliance ID
        RiskType: '',                     // Risk Type
        RiskMitigation: '',               // Risk Mitigation
        PossibleDamage: '',               // Possible Damage
        RiskResponseDescription: '',
        RiskOwner: '',
        Appetite: '',
        UserId: 1,
        IncidentId: null,
        ReportedBy: null,
        MitigationDueDate: null,
        ModifiedMitigations: null,
        MitigationStatus: '',
        MitigationCompletedDate: null,
        ReviewerCount: null,
        RiskFormDetails: null,
        RecurrenceCount: 1,
        Reviewer: '',
        ReviewerId: null
      },
      selectedExportFormat: '',
    }
  },
  computed: {
    uniqueCriticality() {
      return [...new Set(this.instances.map(i => i.Criticality).filter(Boolean))]
    },
    uniqueStatus() {
      return [...new Set(this.instances.map(i => i.RiskStatus).filter(Boolean))]
    },
    uniqueCategory() {
      return [...new Set(this.instances.map(i => i.Category).filter(Boolean))]
    },
    uniquePriority() {
      return [...new Set(this.instances.map(i => i.RiskPriority).filter(Boolean))]
    },
    uniqueRiskIds() {
      return [...new Set(this.instances.map(i => i.RiskId).filter(Boolean))]
    },
    uniqueDepartment() {
      return [...new Set(this.instances.map(i => i.DepartmentName).filter(Boolean))]
    },
    uniqueBusinessUnit() {
      return [...new Set(this.instances.map(i => i.BusinessUnitName).filter(Boolean))]
    },
    filteredInstances() {
      let filtered = this.instances.filter(i =>
        (!this.selectedCriticality || i.Criticality === this.selectedCriticality) &&
        (!this.selectedStatus || i.RiskStatus === this.selectedStatus) &&
        (!this.selectedCategory || i.Category === this.selectedCategory) &&
        (!this.selectedPriority || i.RiskPriority === this.selectedPriority) &&
        (!this.selectedDepartment || i.DepartmentName === this.selectedDepartment) &&
        (!this.selectedBusinessUnit || i.BusinessUnitName === this.selectedBusinessUnit)
      )
      
      if (this.searchQuery) {
        const query = this.searchQuery.toLowerCase()
        filtered = filtered.filter(instance => 
          (instance.RiskDescription && instance.RiskDescription.toLowerCase().includes(query)) ||
          (instance.RiskId && instance.RiskId.toString().includes(query)) ||
          (instance.Category && instance.Category.toLowerCase().includes(query)) ||
          (instance.RiskStatus && instance.RiskStatus.toLowerCase().includes(query)) ||
          (instance.Criticality && instance.Criticality.toLowerCase().includes(query)) ||
          (instance.DepartmentName && instance.DepartmentName.toLowerCase().includes(query)) ||
          (instance.BusinessUnitName && instance.BusinessUnitName.toLowerCase().includes(query))
        )
      }
      
      // Transform data for DynamicTable
      return filtered.map(instance => ({
        ...instance,
        Origin: 'MANUAL', // Add Origin field for the table
        RiskId: instance.RiskId || 'N/A',
        Category: instance.Category || 'N/A',
        Criticality: instance.Criticality || 'Low',
        RiskStatus: instance.RiskStatus || 'Open',
        RiskDescription: instance.RiskDescription || 'No description available',
        DepartmentName: instance.DepartmentName || 'N/A',
        BusinessUnitName: instance.BusinessUnitName || 'N/A'
      }))
    },
    // Filter configurations for CustomDropdown components
    criticalityFilter() {
      return {
        name: 'criticality',
        label: 'Criticality',
        values: [
          { value: '', label: 'All Criticality' },
          ...this.uniqueCriticality.map(c => ({ value: c, label: c }))
        ],
        defaultValue: ''
      }
    },
    statusFilter() {
      return {
        name: 'status',
        label: 'Status',
        values: [
          { value: '', label: 'All Status' },
          ...this.uniqueStatus.map(s => ({ value: s, label: s }))
        ],
        defaultValue: ''
      }
    },
    categoryFilter() {
      return {
        name: 'category',
        label: 'Category',
        values: [
          { value: '', label: 'All Category' },
          ...this.uniqueCategory.map(cat => ({ value: cat, label: cat }))
        ],
        defaultValue: ''
      }
    },
    priorityFilter() {
      return {
        name: 'priority',
        label: 'Priority',
        values: [
          { value: '', label: 'All Priority' },
          ...this.uniquePriority.map(p => ({ value: p, label: p }))
        ],
        defaultValue: ''
      }
    },
    departmentFilter() {
      return {
        name: 'department',
        label: 'Department',
        values: [
          { value: '', label: 'All Department' },
          ...this.uniqueDepartment.map(dept => ({ value: dept, label: dept }))
        ],
        defaultValue: ''
      }
    },
    businessUnitFilter() {
      return {
        name: 'businessUnit',
        label: 'Business Unit',
        values: [
          { value: '', label: 'All Business Unit' },
          ...this.uniqueBusinessUnit.map(bu => ({ value: bu, label: bu }))
        ],
        defaultValue: ''
      }
    },
    // Table columns configuration for DynamicTable
    tableColumns() {
      return [
        {
          key: 'RiskId',
          label: 'RISK ID',
          sortable: true,
          headerClass: 'risk-instance-id',
          cellClass: 'risk-instance-id'
        },
        {
          key: 'RiskDescription',
          label: 'RISK DESCRIPTION',
          sortable: true,
          cellClass: 'risk-instance-description-cell'
        },
        {
          key: 'Origin',
          label: 'ORIGIN',
          sortable: true,
          cellClass: 'risk-instance-origin-cell'
        },
        {
          key: 'Category',
          label: 'CATEGORY',
          sortable: true,
          cellClass: 'risk-instance-category-cell'
        },
        {
          key: 'Criticality',
          label: 'CRITICALITY',
          sortable: true,
          cellClass: 'risk-instance-criticality-cell'
        },
        {
          key: 'RiskStatus',
          label: 'RISK STATUS',
          sortable: true,
          cellClass: 'risk-instance-status-cell',
          slot: true
        },
        {
          key: 'DepartmentName',
          label: 'DEPARTMENT',
          sortable: true,
          cellClass: 'risk-instance-department-cell'
        },
        {
          key: 'BusinessUnitName',
          label: 'BUSINESS UNIT',
          sortable: true,
          cellClass: 'risk-instance-business-unit-cell'
        }
      ]
    }
  },
  mounted() {
    this.fetchInstances()
  },
  methods: {
    applyFilters() {
      // Filter logic is handled in computed properties
    },
    
    sanitizeQueryParams(params) {
      const processed = {}
      
      for (const [key, value] of Object.entries(params)) {
        if (value === null || value === undefined || value === '') continue
        processed[key] = value
      }
      
      return processed
    },
    
    fetchInstances() {
      axios.get(API_ENDPOINTS.RISK_INSTANCES)
        .then(response => {
          this.instances = response.data
          console.log('Fetched risk instances:', this.instances.length)
        })
        .catch(error => {
          console.error('Error fetching risk instances:', error)
          
          // Check if it's an access denied error
          if (AccessUtils.handleApiError(error, 'view risk instances')) {
            return // Access denied popup already shown
          }
          
          this.tryAlternativeEndpoint()
        })
    },
    
    tryAlternativeEndpoint() {
      console.log('Trying alternative endpoint...')
      axios.get(API_ENDPOINTS.RISK_INSTANCES)
        .then(response => {
          this.instances = response.data
          console.log('Fetched risk instances from alternative endpoint:', this.instances.length)
        })
        .catch(error => {
          console.error('Error with alternative endpoint:', error)
        })
    },
    
    validateResponseData(data) {
      if (!Array.isArray(data)) {
        console.error('Expected array response, got:', typeof data)
        return []
      }
      
      return data
    },
    
    viewInstanceDetails(instanceId) {
      this.$router.push(`/view-instance/${instanceId}`)
    },
    
    handleRowSelect(data) {
      console.log('Row selected:', data)
    },
    
    handleRowClick(row) {
      this.viewInstanceDetails(row.RiskInstanceId);
    },

    getRowClass(row) {
      const baseClass = 'dynamic-table-row';
      if (!row.Criticality) return baseClass;
      
      const criticality = row.Criticality.toLowerCase();
      return `${baseClass} criticality-${criticality}`;
    },
    
    async sendPushNotification(riskData) {
      try {
        const notificationData = {
          title: 'Risk Instance Update',
          message: riskData.message || `Risk instance "${riskData.RiskDescription || 'Untitled Risk'}" has been updated in the Risk module.`,
          category: 'risk',
          priority: 'high',
          user_id: 'default_user' // You can replace this with actual user ID
        };
        const response = await axios.post(API_ENDPOINTS.PUSH_NOTIFICATION, notificationData);
        if (response.status === 200) {
          console.log('Push notification sent successfully');
        } else {
          console.error('Failed to send push notification');
        }
      } catch (error) {
        console.error('Error sending push notification:', error);
      }
    },
    
    handleRiskIdSelect() {
      console.log('🔍 Risk ID selected:', this.selectedRiskId)
      console.log('📊 Available instances:', this.instances.length)
      
      const selected = this.instances.find(i => i.RiskId == this.selectedRiskId)
      
      if (selected) {
        console.log('✅ Found selected risk instance:', selected)
        console.log('📋 Fetching data for all fields...')
        
        // Log individual field values being fetched
        console.log('Field mapping:')
        console.log('- RiskTitle:', selected.RiskTitle)
        console.log('- RiskDescription:', selected.RiskDescription)
        console.log('- Criticality:', selected.Criticality)
        console.log('- Category:', selected.Category)
        console.log('- RiskLikelihood:', selected.RiskLikelihood)
        console.log('- RiskImpact:', selected.RiskImpact)
        console.log('- RiskExposureRating:', selected.RiskExposureRating)
        console.log('- RiskPriority:', selected.RiskPriority)
        console.log('- RiskResponseType:', selected.RiskResponseType)
        console.log('- RiskStatus:', selected.RiskStatus)
        console.log('- BusinessImpact:', selected.BusinessImpact)
        console.log('- Origin:', selected.Origin)
        console.log('- ComplianceId:', selected.ComplianceId)
        console.log('- RiskType:', selected.RiskType)
        console.log('- RiskMitigation:', selected.RiskMitigation)
        console.log('- PossibleDamage:', selected.PossibleDamage)
        
        // Fill the form with ALL available fields from database
        this.newInstance = {
          RiskId: selected.RiskId || null,
          RiskTitle: selected.RiskTitle || '',                           // Title
          RiskDescription: selected.RiskDescription || '',               // Description
          Criticality: selected.Criticality || '',                       // Criticality
          Category: selected.Category || '',                             // Category
          RiskLikelihood: selected.RiskLikelihood || '',                 // Risk Likelihood
          RiskImpact: selected.RiskImpact || '',                         // Risk Impact
          RiskExposureRating: selected.RiskExposureRating || '',         // Risk Exposure Rating
          RiskPriority: selected.RiskPriority || '',                     // Risk Priority
          RiskResponseType: selected.RiskResponseType || '',             // Response Type
          RiskStatus: selected.RiskStatus || 'Open',                     // Risk Status
          BusinessImpact: selected.BusinessImpact || '',                 // Business Impact
          Origin: selected.Origin || '',                                 // Origin
          ComplianceId: selected.ComplianceId || null,                   // Compliance ID
          RiskType: selected.RiskType || '',                             // Risk Type
          RiskMitigation: selected.RiskMitigation || '',                 // Risk Mitigation
          PossibleDamage: selected.PossibleDamage || '',                 // Possible Damage
          RiskResponseDescription: selected.RiskResponseDescription || '',
          RiskOwner: selected.RiskOwner || '',
          Appetite: selected.Appetite || '',
          UserId: selected.UserId || 1,
          IncidentId: selected.IncidentId || null,
          ReportedBy: selected.ReportedBy || null,
          MitigationDueDate: selected.MitigationDueDate || null,
          ModifiedMitigations: selected.ModifiedMitigations || null,
          MitigationStatus: selected.MitigationStatus || '',
          MitigationCompletedDate: selected.MitigationCompletedDate || null,
          ReviewerCount: selected.ReviewerCount || null,
          RiskFormDetails: selected.RiskFormDetails || null,
          RecurrenceCount: selected.RecurrenceCount || 1,
          Reviewer: selected.Reviewer || '',
          ReviewerId: selected.ReviewerId || null
        }
        
        console.log('✅ Form populated with data:', this.newInstance)
        console.log('🎯 All fields have been filled from database!')
        
      } else {
        console.log('❌ No risk instance found for RiskId:', this.selectedRiskId)
      }
    },
    
    submitInstance() {
      const formData = {
        RiskId: parseInt(this.newInstance.RiskId) || null,
        RiskTitle: this.newInstance.RiskTitle,
        RiskDescription: this.newInstance.RiskDescription,
        Criticality: this.newInstance.Criticality,
        Category: this.newInstance.Category,
        RiskLikelihood: parseFloat(this.newInstance.RiskLikelihood) || 0,
        RiskImpact: parseFloat(this.newInstance.RiskImpact) || 0,
        RiskExposureRating: this.newInstance.RiskExposureRating ? 
          parseFloat(this.newInstance.RiskExposureRating) : null,
        RiskPriority: this.newInstance.RiskPriority,
        RiskResponseType: this.newInstance.RiskResponseType,
        RiskStatus: this.newInstance.RiskStatus,
        BusinessImpact: this.newInstance.BusinessImpact,
        Origin: this.newInstance.Origin,
        ComplianceId: parseInt(this.newInstance.ComplianceId) || null,
        RiskType: this.newInstance.RiskType,
        RiskMitigation: this.newInstance.RiskMitigation,
        PossibleDamage: this.newInstance.PossibleDamage,
        RiskResponseDescription: this.newInstance.RiskResponseDescription,
        RiskOwner: this.newInstance.RiskOwner,
        Appetite: this.newInstance.Appetite,
        UserId: parseInt(this.newInstance.UserId) || null,
        IncidentId: parseInt(this.newInstance.IncidentId) || null,
        ReportedBy: parseInt(this.newInstance.ReportedBy) || null,
        MitigationDueDate: this.newInstance.MitigationDueDate,
        ModifiedMitigations: this.newInstance.ModifiedMitigations,
        MitigationStatus: this.newInstance.MitigationStatus,
        MitigationCompletedDate: this.newInstance.MitigationCompletedDate,
        ReviewerCount: parseInt(this.newInstance.ReviewerCount) || null,
        RiskFormDetails: this.newInstance.RiskFormDetails,
        RecurrenceCount: parseInt(this.newInstance.RecurrenceCount) || 1,
        Reviewer: this.newInstance.Reviewer,
        ReviewerId: parseInt(this.newInstance.ReviewerId) || null
      }
      
              axios.post(API_ENDPOINTS.CREATE_RISK_INSTANCE, formData)
        .then(response => {
          this.instances.push(response.data)
          
          this.newInstance = {
            RiskId: null,
            RiskTitle: '',                    // Title
            RiskDescription: '',              // Description
            Criticality: '',                  // Criticality
            Category: '',                     // Category
            RiskLikelihood: '',               // Risk Likelihood
            RiskImpact: '',                   // Risk Impact
            RiskExposureRating: '',           // Risk Exposure Rating
            RiskPriority: '',                 // Risk Priority
            RiskResponseType: '',             // Response Type
            RiskStatus: 'Open',               // Risk Status
            BusinessImpact: '',               // Business Impact
            Origin: '',                       // Origin
            ComplianceId: null,               // Compliance ID
            RiskType: '',                     // Risk Type
            RiskMitigation: '',               // Risk Mitigation
            PossibleDamage: '',               // Possible Damage
            RiskResponseDescription: '',
            RiskOwner: '',
            Appetite: '',
            UserId: 1,
            IncidentId: null,
            ReportedBy: null,
            MitigationDueDate: null,
            ModifiedMitigations: null,
            MitigationStatus: '',
            MitigationCompletedDate: null,
            ReviewerCount: null,
            RiskFormDetails: null,
            RecurrenceCount: 1,
            Reviewer: '',
            ReviewerId: null
          }
          
          // Reset the Risk ID dropdown
          this.selectedRiskId = ''
          
          this.showAddForm = false
          this.$popup.success('Risk instance added successfully!')
          
          // Send push notification for successful creation
          this.sendPushNotification({
            RiskDescription: formData.RiskDescription,
            message: `A new risk instance "${formData.RiskDescription || 'Untitled Risk'}" has been created in the Risk module.`
          })
        })
        .catch(error => {
          console.error('Error adding risk instance:', error.response?.data || error.message)
          
          // Check if it's an access denied error
          if (AccessUtils.handleApiError(error, 'create risk instances')) {
            return // Access denied popup already shown
          }
          
          this.$popup.error('Error adding risk instance. Please check your data and try again.')
          
          // Send push notification for failed creation
          this.sendPushNotification({
            RiskDescription: formData.RiskDescription,
            message: `Failed to create risk instance "${formData.RiskDescription || 'Untitled Risk'}". Please check your data and try again.`
          })
        })
    },
    async exportRiskInstances() {
      if (!this.selectedExportFormat) return;
      try {
        const exportData = this.filteredInstances;
        const payload = {
          export_format: this.selectedExportFormat,
          risk_data: exportData,
          user_id: 'default_user',
          file_name: 'risk_instances_export'
        };
        const response = await axios.post(API_ENDPOINTS.EXPORT_RISK_REGISTER, payload);
        const result = response.data;
        if (result.success && result.file_url) {
          window.open(result.file_url, '_blank');
          if (this.$popup) {
            this.$popup.success('Export completed successfully!', 'Export Success');
          } else if (window.PopupService) {
            window.PopupService.success('Export completed successfully!', 'Export Success');
          }
        } else {
          if (this.$popup) {
            this.$popup.error('Export failed: ' + (result.error || 'Unknown error'), 'Export Error');
          } else if (window.PopupService) {
            window.PopupService.error('Export failed: ' + (result.error || 'Unknown error'), 'Export Error');
          }
        }
      } catch (error) {
        if (this.$popup) {
          this.$popup.error('Export error: ' + error.message, 'Export Error');
        } else if (window.PopupService) {
          window.PopupService.error('Export error: ' + error.message, 'Export Error');
        }
      }
    }
  }
}
</script>