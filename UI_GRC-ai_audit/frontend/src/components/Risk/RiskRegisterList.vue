<template>
  <div class="risk-register-container">
    <!-- Export Controls -->
    <div class="risk-register-export-controls" style="display: flex; justify-content: flex-end; align-items: center; gap: 8px; margin-bottom: 16px;">
      <button @click="refreshRisks" class="risk-register-refresh-btn" style="padding: 6px 12px; border-radius: 8px; border: 1px solid #e2e8f0; font-size: 0.85rem; font-weight: 500; cursor: pointer; background: #fff; color: #4a5568; transition: all 0.2s;">
        <i class="fas fa-sync-alt"></i> Refresh
      </button>
      <select v-model="selectedExportFormat" class="risk-register-export-dropdown" style="min-width: 120px; height: 32px; border-radius: 8px; border: 1.5px solid #e2e8f0; font-size: 0.85rem; padding: 0 10px; background: #fff; color: #222;">
        <option value="" disabled>Select format</option>
        <option value="xlsx">Excel (.xlsx)</option>
        <option value="pdf">PDF (.pdf)</option>
        <option value="csv">CSV (.csv)</option>
        <option value="json">JSON (.json)</option>
        <option value="xml">XML (.xml)</option>
        <option value="txt">Text (.txt)</option>
      </select>
      <button @click="exportRiskRegister" :disabled="!selectedExportFormat" style="padding: 6px 16px; border-radius: 8px; border: none; font-size: 0.85rem; font-weight: 600; cursor: pointer; background: #4f6cff; color: #fff; transition: background 0.2s;">
        Export
      </button>
    </div>
    <!-- Add PopupModal component -->
    <PopupModal />
    
    <div class="risk-register-header-row">
      <h2 class="risk-register-title"> Risk Register List</h2>
    </div>
    
    <!-- Filters Section - Search bar and dropdowns -->
    <div class="risk-register-filters-section">
      <!-- Search bar row -->
      <div class="risk-register-search-row">
        <Dynamicalsearch 
          v-model="searchQuery" 
          placeholder="Search risks..."
        />
      </div>
      
      <!-- Dropdowns row -->
      <div class="risk-register-dropdowns-row">
        <CustomDropdown
          :config="criticalityFilter"
          v-model="selectedCriticality"
          @change="handleFilterChange"
        />
        <CustomDropdown
          :config="categoryFilter"
          v-model="selectedCategory"
          @change="handleFilterChange"
        />
        <CustomDropdown
          :config="departmentFilter"
          v-model="selectedDepartment"
          @change="handleFilterChange"
        />
        <CustomDropdown
          :config="businessUnitFilter"
          v-model="selectedBusinessUnit"
          @change="handleFilterChange"
        />
      </div>
    </div>

    <!-- Criticality Legend -->
    <div class="risk-register-legend">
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
      :data="tableData"
      :columns="tableColumns"
      :filters="[]"
      :show-checkbox="false"
      :show-actions="false"
      :show-pagination="true"
      :default-page-size="10"
      unique-key="RiskId"
      :get-row-class="getRowClass"
      @filter-change="handleFilterChange"
      @sort-change="handleSortChange"
      @page-change="handlePageChange"
      @row-click="handleRowClick"
    >
      <template #cell-RiskTitle="{ row }">
        <div class="risk-register-title-cell" :class="{ 'risk-register-new-row': isNewRisk(row) }">
          {{ row.RiskTitle }}
          <span v-if="isNewRisk(row)" class="risk-register-new-badge">NEW</span>
        </div>
      </template>
    </DynamicTable>
  </div>
</template>

<script>
import './RiskRegisterList.css'
import axios from 'axios'
import DynamicTable from '../DynamicTable.vue'
import Dynamicalsearch from '../Dynamicalsearch.vue'
import CustomDropdown from '../CustomDropdown.vue'
import { PopupModal } from '@/modules/popup'
import { API_ENDPOINTS } from '../../config/api.js'

export default {
  name: 'RiskRegisterList',
  components: {
    DynamicTable,
    Dynamicalsearch,
    CustomDropdown,
    PopupModal
  },
  data() {
    return {
      risks: [],
      selectedCriticality: '',
      selectedCategory: '',
      selectedDepartment: '',
      selectedBusinessUnit: '',
      searchQuery: '',
      loading: false,
      selectedExportFormat: '',
      // Filter configurations for CustomDropdown
      criticalityFilter: {
        name: 'criticality',
        label: 'Criticality',
        values: [],
        defaultValue: ''
      },
      categoryFilter: {
        name: 'category',
        label: 'Category',
        values: [],
        defaultValue: ''
      },
      departmentFilter: {
        name: 'department',
        label: 'Department',
        values: [],
        defaultValue: ''
      },
      businessUnitFilter: {
        name: 'businessUnit',
        label: 'Business Unit',
        values: [],
        defaultValue: ''
      },
      // Table columns configuration
      tableColumns: [
        {
          key: 'RiskTitle',
          label: 'RISK TITLE',
          sortable: true
        },
        {
          key: 'RiskType',
          label: 'RISK TYPE',
          sortable: true
        },
        {
          key: 'Category',
          label: 'CATEGORY',
          sortable: true
        },
        {
          key: 'Criticality',
          label: 'CRITICALITY',
          sortable: true
        },
        {
          key: 'DepartmentName',
          label: 'DEPARTMENT',
          sortable: true
        },
        {
          key: 'BusinessUnitName',
          label: 'BUSINESS UNIT',
          sortable: true
        }
      ]
    }
  },
  computed: {
    uniqueCriticality() {
      return [...new Set(this.risks.map(i => i.Criticality).filter(Boolean))]
    },
    uniqueCategory() {
      return [...new Set(this.risks.map(i => i.Category).filter(Boolean))]
    },
    uniqueDepartment() {
      return [...new Set(this.risks.map(i => i.DepartmentName).filter(Boolean))]
    },
    uniqueBusinessUnit() {
      return [...new Set(this.risks.map(i => i.BusinessUnitName).filter(Boolean))]
    },

    filteredRisks() {
      let filtered = this.risks
      
      // Search filter - add type checking to prevent toLowerCase error
      if (this.searchQuery && typeof this.searchQuery === 'string' && this.searchQuery.trim() !== '') {
        const query = this.searchQuery.toLowerCase()
        filtered = filtered.filter(risk =>
          (risk.RiskTitle && risk.RiskTitle.toLowerCase().includes(query)) ||
          (risk.RiskDescription && risk.RiskDescription.toLowerCase().includes(query)) ||
          (risk.Category && risk.Category.toLowerCase().includes(query)) ||
          (risk.Criticality && risk.Criticality.toLowerCase().includes(query)) ||
          (risk.DepartmentName && risk.DepartmentName.toLowerCase().includes(query)) ||
          (risk.BusinessUnitName && risk.BusinessUnitName.toLowerCase().includes(query))
        )
      }
      
      // Criticality filter
      if (this.selectedCriticality) {
        filtered = filtered.filter(risk => risk.Criticality === this.selectedCriticality)
      }
      
      // Category filter
      if (this.selectedCategory) {
        filtered = filtered.filter(risk => risk.Category === this.selectedCategory)
      }
      
      // Department filter
      if (this.selectedDepartment) {
        filtered = filtered.filter(risk => risk.DepartmentName === this.selectedDepartment)
      }
      
      // Business Unit filter
      if (this.selectedBusinessUnit) {
        filtered = filtered.filter(risk => risk.BusinessUnitName === this.selectedBusinessUnit)
      }
      
      // Sort by creation date - newest first
      filtered.sort((a, b) => {
        const dateA = new Date(a.CreatedAt || '1970-01-01')
        const dateB = new Date(b.CreatedAt || '1970-01-01')
        return dateB - dateA // Descending order (newest first)
      })
      
      return filtered
    },
    
    // Transform data for DynamicTable with proper status formatting
    tableData() {
      return this.filteredRisks.map(risk => ({
        ...risk,
        RiskType: risk.RiskType || 'N/A',
        DepartmentName: risk.DepartmentName || 'N/A',
        BusinessUnitName: risk.BusinessUnitName || 'N/A'
      }))
    }
  },
  watch: {
    searchQuery() {
      // Reset to first page when search changes
    },
    selectedCriticality() {
      // Reset to first page when filter changes
    },
    selectedCategory() {
      // Reset to first page when filter changes
    }
  },
  mounted() {
    this.fetchRisks()
  },
  activated() {
    // Refresh data when component becomes active (useful when coming back from other pages)
    console.log('RiskRegisterList activated - refreshing data...')
    this.fetchRisks()
  },
  methods: {
    async fetchRisks() {
      this.loading = true
      try {
        const response = await axios.get(API_ENDPOINTS.RISKS_FOR_DROPDOWN)
        
        // Handle both old and new response formats
        if (response.data.success && response.data.risks) {
          this.risks = response.data.risks
        } else {
          this.risks = response.data
        }
        console.log('Fetched risks:', this.risks.map(r => ({ id: r.RiskId, createdAt: r.CreatedAt })))
        
        // Update filter options (now async)
        await this.updateFilterOptions()
        
        this.loading = false
        
        // Send push notification for successful risk data fetch
        this.sendPushNotification({
          title: 'Risk Register Updated',
          message: `Successfully loaded ${this.risks.length} risks from the Risk Register.`,
          category: 'risk',
          priority: 'medium',
          user_id: 'default_user'
        })
      } catch (error) {
        console.error('Error fetching risks:', error)
        this.loading = false
        
        // Send push notification for error
        this.sendPushNotification({
          title: 'Risk Register Load Failed',
          message: `Failed to load risks from the Risk Register: ${error.response?.data?.error || error.message}`,
          category: 'risk',
          priority: 'high',
          user_id: 'default_user'
        })
      }
    },
    async exportRiskRegister() {
      if (!this.selectedExportFormat) return;
      try {
        // Prepare export data (filtered risks)
        const exportData = this.tableData;
        const payload = {
          export_format: this.selectedExportFormat,
          risk_data: exportData,
          user_id: 'default_user',
          file_name: 'risk_register_export'
        };
        const response = await axios.post(API_ENDPOINTS.EXPORT_RISK_REGISTER, payload);
        const result = response.data;
        if (result.success && result.file_url && result.file_name) {
          // Try to open the file URL in a new tab, fallback to download if it fails
          try {
            const newWindow = window.open(result.file_url, '_blank');
            if (newWindow) {
              if (this.$popup) {
                this.$popup.success('Export completed successfully! File opened in new tab.', 'Export Success');
              } else if (window.PopupService) {
                window.PopupService.success('Export completed successfully! File opened in new tab.', 'Export Success');
              }
            } else {
              // Fallback to download if popup is blocked
              const fileRes = await fetch(result.file_url);
              const blob = await fileRes.blob();
              const url = window.URL.createObjectURL(blob);
              const link = document.createElement('a');
              link.href = url;
              link.setAttribute('download', result.file_name);
              document.body.appendChild(link);
              link.click();
              link.remove();
              window.URL.revokeObjectURL(url);
              if (this.$popup) {
                this.$popup.success('Export completed successfully! File downloaded.', 'Export Success');
              } else if (window.PopupService) {
                window.PopupService.success('Export completed successfully! File downloaded.', 'Export Success');
              }
            }
          } catch (downloadErr) {
            // Fallback to download if window.open fails
            const fileRes = await fetch(result.file_url);
            const blob = await fileRes.blob();
            const url = window.URL.createObjectURL(blob);
            const link = document.createElement('a');
            link.href = url;
            link.setAttribute('download', result.file_name);
            document.body.appendChild(link);
            link.click();
            link.remove();
            window.URL.revokeObjectURL(url);
            if (this.$popup) {
              this.$popup.success('Export completed successfully! File downloaded.', 'Export Success');
            } else if (window.PopupService) {
              window.PopupService.success('Export completed successfully! File downloaded.', 'Export Success');
            }
            console.error(downloadErr);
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
    },
    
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
    
    async updateFilterOptions() {
      // Update criticality filter options
      const criticalityOptions = this.uniqueCriticality.map(c => ({
        value: c,
        label: c
      }))
      this.criticalityFilter.values = [
        { value: '', label: 'All Criticality' },
        ...criticalityOptions
      ]
      
      // Update category filter options
      const categoryOptions = this.uniqueCategory.map(cat => ({
        value: cat,
        label: cat
      }))
      this.categoryFilter.values = [
        { value: '', label: 'All Category' },
        ...categoryOptions
      ]
      
      // Fetch departments from database
      try {
        const deptResponse = await axios.get(API_ENDPOINTS.RISK_DEPARTMENTS)
        if (deptResponse.data.success && deptResponse.data.departments) {
          this.departmentFilter.values = [
            { value: '', label: 'All Department' },
            ...deptResponse.data.departments
          ]
        }
      } catch (error) {
        console.error('Error fetching departments:', error)
        // Fallback to computed departments
        const departmentOptions = this.uniqueDepartment.map(dept => ({
          value: dept,
          label: dept
        }))
        this.departmentFilter.values = [
          { value: '', label: 'All Department' },
          ...departmentOptions
        ]
      }
      
      // Fetch business units from database
      try {
        const buResponse = await axios.get(API_ENDPOINTS.RISK_BUSINESS_UNITS)
        if (buResponse.data.success && buResponse.data.business_units) {
          this.businessUnitFilter.values = [
            { value: '', label: 'All Business Unit' },
            ...buResponse.data.business_units
          ]
        }
      } catch (error) {
        console.error('Error fetching business units:', error)
        // Fallback to computed business units
        const businessUnitOptions = this.uniqueBusinessUnit.map(bu => ({
          value: bu,
          label: bu
        }))
        this.businessUnitFilter.values = [
          { value: '', label: 'All Business Unit' },
          ...businessUnitOptions
        ]
      }
    },
    
    handleSearch(value) {
      this.searchQuery = value
    },
    
    handleFilterChange(filter) {
      if (filter.name === 'criticality') {
        this.selectedCriticality = filter.value
      } else if (filter.name === 'category') {
        this.selectedCategory = filter.value
      } else if (filter.name === 'department') {
        this.selectedDepartment = filter.value
      } else if (filter.name === 'businessUnit') {
        this.selectedBusinessUnit = filter.value
      }
    },
    
    handleSortChange(sortInfo) {
      // Handle sorting if needed
      console.log('Sort changed:', sortInfo)
    },
    
    handlePageChange(page) {
      // Handle page change if needed
      console.log('Page changed:', page)
    },
    
    handleRowClick(row) {
      this.viewRiskDetails(row.RiskId);
    },

    getRowClass(row) {
      const baseClass = 'dynamic-table-row';
      if (!row.Criticality) return baseClass;
      
      const criticality = row.Criticality.toLowerCase();
      return `${baseClass} criticality-${criticality}`;
    },

    viewRiskDetails(riskId) {
      // Find the risk data for the notification
      const risk = this.risks.find(r => r.RiskId === riskId)
      
      // Send push notification for risk view action
      this.sendPushNotification({
        title: 'Risk Details Viewed',
        message: `Risk "${risk?.RiskTitle || 'Untitled Risk'}" (ID: ${riskId}) details have been viewed.`,
        category: 'risk',
        priority: 'low',
        user_id: 'default_user'
      })
      
      this.$router.push(`/view-risk/${riskId}`)
    },

    getCriticalityClass(criticality) {
      if (!criticality || typeof criticality !== 'string') return ''
      
      criticality = criticality.toLowerCase()
      if (criticality === 'critical') return 'risk-register-priority-critical'
      if (criticality === 'high') return 'risk-register-priority-high'
      if (criticality === 'medium') return 'risk-register-priority-medium'
      if (criticality === 'low') return 'risk-register-priority-low'
      return ''
    },

    formatDate(dateString) {
      if (!dateString) return 'N/A'
      
      const date = new Date(dateString)
      return date.toLocaleDateString()
    },



    isNewRisk(risk) {
      // Check if a risk was created in the last 2 hours (more generous for testing)
      if (!risk.CreatedAt) {
        console.log('No CreatedAt field for risk:', risk.RiskId)
        return false
      }
      
      const now = new Date()
      const riskCreatedAt = new Date(risk.CreatedAt)
      const timeDifference = now - riskCreatedAt
      const hoursInMilliseconds = 2 * 60 * 60 * 1000 // 2 hours for testing (was 24 hours)
      
      console.log('Risk', risk.RiskId, ':', {
        CreatedAt: risk.CreatedAt,
        parsedDate: riskCreatedAt,
        now: now,
        timeDifference: timeDifference,
        timeDifferenceHours: timeDifference / (60 * 60 * 1000),
        hoursInMs: hoursInMilliseconds,
        isNew: timeDifference <= hoursInMilliseconds
      })
      
      return timeDifference <= hoursInMilliseconds
    },

    refreshRisks() {
      this.fetchRisks();
      this.sendPushNotification({
        title: 'Risk Register Refreshed',
        message: 'Risk Register data has been refreshed.',
        category: 'risk',
        priority: 'medium',
        user_id: 'default_user'
      });
    }
  }
}
</script>