<template>
  <div class="audit-management-container">
    <div class="header-section">
      <h1>Compliance Management</h1>
      <div class="header-actions">
        <!-- Export Section -->
        <div class="export-section">
          <select v-model="selectedFormat" class="format-select">
            <option value="xlsx">Excel (.xlsx)</option>
            <option value="csv">CSV (.csv)</option>
            <option value="pdf">PDF (.pdf)</option>
            <option value="json">JSON (.json)</option>
            <option value="xml">XML (.xml)</option>
          </select>
          <button class="btn btn-primary" @click="handleExport(selectedFormat)">
            <i class="fas fa-download"></i>
            Export
          </button>
        </div>
        <button class="btn btn-outline" @click="goBack">
          <i class="fas fa-arrow-left"></i>
          Back
        </button>
      </div>
    </div>

    <!-- Filter Section -->
    <div class="filter-section">
      <div class="filter-controls" style="display: flex; flex-direction: row; align-items: flex-end; gap: 24px; flex-wrap: nowrap; justify-content: flex-start; width: 100%;">
        <div class="filter-group" style="display: flex; flex-direction: column; gap: 8px; min-width: 250px; flex: 0 0 auto;">
          <label for="framework-filter" style="font-size: 12px; font-weight: 600; color: #374151; text-transform: uppercase; letter-spacing: 0.5px; margin-bottom: 4px;">Filter by Framework:</label>
          <select 
            id="framework-filter" 
            v-model="selectedFramework" 
            @change="handleFrameworkChange"
            class="framework-select"
            style="padding: 10px 12px; border: 1px solid #d1d5db; border-radius: 6px; background: #ffffff; color: #374151; font-size: 14px; font-weight: 500; outline: none; min-width: 250px;"
          >
            <option value="">All Frameworks</option>
            <option 
              v-for="framework in frameworks" 
              :key="framework.FrameworkId" 
              :value="framework.FrameworkId"
            >
              {{ framework.FrameworkName }}
            </option>
          </select>
        </div>
        
        <div class="filter-group" style="display: flex; flex-direction: column; gap: 8px; min-width: 200px; flex: 0 0 auto;">
          <label for="status-filter" style="font-size: 12px; font-weight: 600; color: #374151; text-transform: uppercase; letter-spacing: 0.5px; margin-bottom: 4px;">Filter by Status:</label>
          <select 
            id="status-filter" 
            v-model="selectedStatus" 
            @change="handleStatusChange"
            class="status-select"
            style="padding: 10px 12px; border: 1px solid #d1d5db; border-radius: 6px; background: #ffffff; color: #374151; font-size: 14px; font-weight: 500; outline: none; min-width: 200px;"
          >
            <option value="">All Statuses</option>
            <option value="Fully Compliant">Fully Compliant</option>
            <option value="Partially Compliant">Partially Compliant</option>
            <option value="Non Compliant">Non Compliant</option>
            <option value="Not Audited">Not Audited</option>
          </select>
        </div>
        
        <div class="filter-group" style="display: flex; flex-direction: column; gap: 8px; min-width: 200px; flex: 0 0 auto;">
          <label for="category-filter" style="font-size: 12px; font-weight: 600; color: #374151; text-transform: uppercase; letter-spacing: 0.5px; margin-bottom: 4px;">Filter by Category:</label>
          <select 
            id="category-filter" 
            v-model="selectedCategory" 
            @change="handleCategoryChange"
            class="category-select"
            style="padding: 10px 12px; border: 1px solid #d1d5db; border-radius: 6px; background: #ffffff; color: #374151; font-size: 14px; font-weight: 500; outline: none; min-width: 200px;"
          >
            <option value="">All Categories</option>
            <option 
              v-for="category in categories" 
              :key="category" 
              :value="category"
            >
              {{ category }}
            </option>
          </select>
        </div>
        
        <div class="filter-group" style="display: flex; flex-direction: column; gap: 8px; min-width: 200px; flex: 0 0 auto;">
          <label for="business-unit-filter" style="font-size: 12px; font-weight: 600; color: #374151; text-transform: uppercase; letter-spacing: 0.5px; margin-bottom: 4px;">Filter by Business Unit:</label>
          <select 
            id="business-unit-filter" 
            v-model="selectedBusinessUnit" 
            @change="handleBusinessUnitChange"
            class="business-unit-select"
            style="padding: 10px 12px; border: 1px solid #d1d5db; border-radius: 6px; background: #ffffff; color: #374151; font-size: 14px; font-weight: 500; outline: none; min-width: 200px;"
          >
            <option value="">All Business Units</option>
            <option 
              v-for="businessUnit in businessUnits" 
              :key="businessUnit" 
              :value="businessUnit"
            >
              {{ businessUnit }}
            </option>
          </select>
        </div>
        
        <div class="filter-group" style="display: flex; flex-direction: column; gap: 8px; min-width: auto; flex: 0 0 auto; margin-left: auto;">
          <label style="visibility: hidden; height: 20px;">.</label>
          <button class="btn btn-secondary" @click="clearFilters" style="background: #6b7280; color: white; border: 1px solid #6b7280; font-weight: 600; text-transform: uppercase; letter-spacing: 0.5px; font-size: 13px; padding: 10px 16px; border-radius: 6px; display: inline-flex; align-items: center; justify-content: center; gap: 8px; cursor: pointer; white-space: nowrap;">
            <i class="fas fa-times"></i>
            Clear Filters
          </button>
        </div>
      </div>
    </div>

    <!-- Error Message -->
    <div v-if="error" class="error-message">
      <i class="fas fa-exclamation-circle"></i>
      <span>{{ error }}</span>
    </div>

    <!-- Loading State -->
    <div v-if="loading" class="loading-container">
      <div class="professional-loader">
        <div class="loader-spinner">
          <div class="spinner-ring"></div>
        </div>
        <div class="loader-text">
          <h3>Loading Compliance Data</h3>
          <p>Please wait while we retrieve the compliance information...</p>
        </div>
      </div>
    </div>

    <div class="content-wrapper">
      <!-- Data Summary -->
      <div v-if="!loading && filteredCompliances.length > 0" class="data-summary">
        <div class="summary-item">
          <span class="summary-label">Total Compliances:</span>
          <span class="summary-value">{{ filteredCompliances.length }}</span>
        </div>
                 <div class="summary-item">
           <span class="summary-label">Fully Compliant:</span>
           <span class="summary-value">{{ getStatusCount('Fully Compliant') }}</span>
         </div>
         <div class="summary-item">
           <span class="summary-label">Partially Compliant:</span>
           <span class="summary-value">{{ getStatusCount('Partially Compliant') }}</span>
         </div>
         <div class="summary-item">
           <span class="summary-label">Non Compliant:</span>
           <span class="summary-value">{{ getStatusCount('Non Compliant') }}</span>
         </div>
         <div class="summary-item">
           <span class="summary-label">Not Audited:</span>
           <span class="summary-value">{{ getStatusCount('Not Audited') }}</span>
         </div>
      </div>
      
      <div v-if="loading" class="loading-spinner">
        <i class="fas fa-circle-notch fa-spin"></i>
      </div>
      
      <div v-else-if="!filteredCompliances.length" class="no-data">
        <i class="fas fa-inbox"></i>
        <p>No compliances found</p>
      </div>
      
      <!-- Compliance List -->
      <div v-else class="compliances-list-view">
        <DynamicTable
          :data="tableData"
          :columns="tableColumns"
          :show-pagination="true"
          :show-actions="false"
          :unique-key="'ComplianceId'"
          :default-page-size="20"
          :page-size-options="[10, 20, 50, 100, 'all']"
        >
                     <template #cell-AuditId="{ value }">
             <a v-if="value !== 'N/A'" href="#" class="audit-id-link" @click.prevent="handleAuditClick(value)" title="Click to view audit details">
               <i class="fas fa-external-link-alt"></i> {{ value }}
             </a>
             <span v-else>{{ value }}</span>
           </template>
           
           <template #cell-CompletionStatus="{ value }">
             <div class="status-with-icon" :class="getComplianceStatusClass(value)">
               <i :class="getComplianceStatusIcon(value)"></i>
               <span>{{ value }}</span>
             </div>
           </template>
           
           <template #cell-Criticality="{ value }">
             <span class="criticality-badge" :class="getCriticalityClass(value)">{{ value }}</span>
           </template>
        </DynamicTable>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import axios from 'axios'
import { ElMessage } from 'element-plus'
import DynamicTable from '../DynamicTable.vue'
import { API_ENDPOINTS } from '../../config/api.js'

const router = useRouter()

// State
const compliances = ref([])
const frameworks = ref([])
const categories = ref([])
const businessUnits = ref([])
const loading = ref(false)
const error = ref(null)
const selectedFormat = ref('xlsx')
const selectedFramework = ref('')
const selectedStatus = ref('')
const selectedCategory = ref('')
const selectedBusinessUnit = ref('')

// Computed properties
const filteredCompliances = computed(() => {
  let filtered = compliances.value || []

  if (selectedFramework.value) {
    // Find framework name by ID for filtering
    const selectedFrameworkName = frameworks.value.find(f => f.FrameworkId === selectedFramework.value)?.FrameworkName
    if (selectedFrameworkName) {
      filtered = filtered.filter(compliance => compliance.FrameworkName === selectedFrameworkName)
    }
  }

  if (selectedStatus.value) {
    filtered = filtered.filter(compliance => {
      // Check if any audit finding matches the selected status
      if (compliance.AuditFindings && compliance.AuditFindings.length > 0) {
        return compliance.AuditFindings.some(finding => getStatusText(finding.CompletionStatus) === selectedStatus.value)
      } else {
        // If no audit findings, check if status is "Not Audited"
        return selectedStatus.value === 'Not Audited'
      }
    })
  }

  if (selectedCategory.value) {
    filtered = filtered.filter(compliance => compliance.RiskCategory === selectedCategory.value)
  }

  if (selectedBusinessUnit.value) {
    filtered = filtered.filter(compliance => compliance.BusinessUnitsCovered === selectedBusinessUnit.value)
  }

  return filtered
})

// DynamicTable columns
const tableColumns = [
  { key: 'AuditId', label: 'Audit ID', sortable: true, slot: true, width: '100px' },
  { key: 'ComplianceItemDescription', label: 'Compliance', sortable: true, width: '300px' },
  { key: 'BusinessUnitsCovered', label: 'Business Units', sortable: true, width: '150px' },
  { key: 'RiskCategory', label: 'Category', sortable: true, width: '150px' },
  { key: 'Criticality', label: 'Criticality', sortable: true, slot: true, width: '120px' },
  { key: 'CompletionStatus', label: 'Completion Status', sortable: true, slot: true, width: '150px' },
  { key: 'CompliancePerform', label: 'Compliance Perform', sortable: true, width: '150px' },
  { key: 'ComplianceApprove', label: 'Compliance Approve', sortable: true, width: '150px' },
  { key: 'CompletionDate', label: 'Completion Date', sortable: true, width: '130px' }
]

const tableData = computed(() => {
  const flattenedData = []
  
  filteredCompliances.value.forEach(compliance => {
    // If there are audit findings, create a row for each finding
    if (compliance.AuditFindings && compliance.AuditFindings.length > 0) {
      compliance.AuditFindings.forEach(finding => {
        flattenedData.push({
          ComplianceId: compliance.ComplianceId,
          AuditId: finding.AuditId || 'N/A',
          ComplianceItemDescription: compliance.ComplianceItemDescription || 'N/A',
          BusinessUnitsCovered: compliance.BusinessUnitsCovered || 'N/A',
          RiskCategory: compliance.RiskCategory || 'N/A',
          Criticality: compliance.Criticality || 'N/A',
          CompletionStatus: getStatusText(finding.CompletionStatus),
          CompliancePerform: finding.CompliancePerform ? `User ${finding.CompliancePerform}` : 'N/A',
          ComplianceApprove: finding.ComplianceApprove || 'N/A',
          CompletionDate: finding.CompletionDate ? new Date(finding.CompletionDate).toLocaleDateString() : 'N/A'
        })
      })
    } else {
      // If no audit findings, create a single row with default values
      flattenedData.push({
        ComplianceId: compliance.ComplianceId,
        AuditId: 'N/A',
        ComplianceItemDescription: compliance.ComplianceItemDescription || 'N/A',
        BusinessUnitsCovered: compliance.BusinessUnitsCovered || 'N/A',
        RiskCategory: compliance.RiskCategory || 'N/A',
        Criticality: compliance.Criticality || 'N/A',
        CompletionStatus: 'Not Audited',
        CompliancePerform: 'N/A',
        ComplianceApprove: 'N/A',
        CompletionDate: 'N/A'
      })
    }
  })
  
  // Sort by audit status: audited first, not audited last
  return flattenedData.sort((a, b) => {
    const aStatus = a.CompletionStatus
    const bStatus = b.CompletionStatus
    
    // Define priority order: Fully Compliant > Partially Compliant > Non Compliant > Not Audited
    const statusPriority = {
      'Fully Compliant': 1,
      'Partially Compliant': 2,
      'Non Compliant': 3,
      'Not Audited': 4
    }
    
    const aPriority = statusPriority[aStatus] || 5
    const bPriority = statusPriority[bStatus] || 5
    
    return aPriority - bPriority
  })
})

// Fetch data on component mount
onMounted(async () => {
  await Promise.all([
    fetchFrameworks(),
    fetchCategories(),
    fetchBusinessUnits(),
    fetchAllCompliances()
  ])
  
  // Debug categories and business units
  await debugCategoriesAndBusinessUnits()
})

// Methods
async function fetchFrameworks() {
  try {
    const response = await axios.get('/api/compliance/all-policies/frameworks/')
    if (response.data) {
      // Transform the data to match frontend expectations
      frameworks.value = response.data.map(framework => ({
        FrameworkId: framework.id,
        FrameworkName: framework.name,
        Category: framework.category,
        ActiveInactive: framework.status,
        FrameworkDescription: framework.description
      }))
    }
  } catch (err) {
    console.error('Error fetching frameworks:', err)
  }
}

async function fetchCategories() {
  try {
    console.log('Fetching categories from:', API_ENDPOINTS.COMPLIANCE_CATEGORIES_FOR_AUDIT_MANAGEMENT)
    const response = await axios.get(API_ENDPOINTS.COMPLIANCE_CATEGORIES_FOR_AUDIT_MANAGEMENT)
    console.log('Categories response:', response.data)
    
    if (response.data && response.data.success) {
      categories.value = response.data.categories || []
      console.log('Categories loaded:', categories.value)
    } else {
      console.error('Categories response not successful:', response.data)
    }
  } catch (err) {
    console.error('Error fetching categories:', err)
    console.error('Error details:', err.response?.data)
  }
}

async function fetchBusinessUnits() {
  try {
    console.log('Fetching business units from:', API_ENDPOINTS.COMPLIANCE_BUSINESS_UNITS_FOR_AUDIT_MANAGEMENT)
    const response = await axios.get(API_ENDPOINTS.COMPLIANCE_BUSINESS_UNITS_FOR_AUDIT_MANAGEMENT)
    console.log('Business units response:', response.data)
    
    if (response.data && response.data.success) {
      businessUnits.value = response.data.business_units || []
      console.log('Business units loaded:', businessUnits.value)
    } else {
      console.error('Business units response not successful:', response.data)
    }
  } catch (err) {
    console.error('Error fetching business units:', err)
    console.error('Error details:', err.response?.data)
  }
}

async function debugCategoriesAndBusinessUnits() {
  try {
    console.log('Debugging categories and business units...')
    const response = await axios.get('/api/compliance/debug-categories-business-units/')
    console.log('Debug response:', response.data)
  } catch (err) {
    console.error('Debug error:', err)
  }
}

async function fetchAllCompliances() {
  try {
    loading.value = true
    error.value = null
    
    const response = await axios.get('/api/compliance/all-for-audit-management/public/')
    console.log('API Response:', response.data)
    
    // The backend returns the data in a specific format
    if (response.data && response.data.success) {
      compliances.value = response.data.compliances || []
    } else {
      throw new Error('Invalid response format from server')
    }
  } catch (err) {
    console.error('Error fetching compliances:', err)
    error.value = 'Failed to fetch compliances. Please try again.'
    compliances.value = []
  } finally {
    loading.value = false
  }
}

function handleFrameworkChange() {
  // Filter will be applied automatically through computed property
}

function handleStatusChange() {
  // Filter will be applied automatically through computed property
}

function handleCategoryChange() {
  // Filter will be applied automatically through computed property
}

function handleBusinessUnitChange() {
  // Filter will be applied automatically through computed property
}

function clearFilters() {
  selectedFramework.value = ''
  selectedStatus.value = ''
  selectedCategory.value = ''
  selectedBusinessUnit.value = ''
}

function getStatusCount(status) {
  let count = 0
  filteredCompliances.value.forEach(compliance => {
    if (compliance.AuditFindings && compliance.AuditFindings.length > 0) {
      compliance.AuditFindings.forEach(finding => {
        const findingStatus = getStatusText(finding.CompletionStatus)
        if (findingStatus === status) {
          count++
        }
      })
    } else if (status === 'Not Audited') {
      count++
    }
  })
  return count
}

function getComplianceStatusClass(status) {
  if (!status) return 'not-audited'
  
  const statusLower = status.toLowerCase()
  
  // Map numeric status codes to readable status
  if (status === '0' || statusLower.includes('not started')) {
    return 'not-audited'
  }
  
  if (status === '1' || statusLower.includes('in progress')) {
    return 'partially-compliant'
  }
  
  if (status === '2' || statusLower.includes('completed')) {
    return 'fully-compliant'
  }
  
  if (status === '3' || statusLower.includes('not applicable')) {
    return 'non-compliant'
  }
  
  if (statusLower.includes('fully compliant')) {
    return 'fully-compliant'
  }
  
  if (statusLower.includes('partially compliant')) {
    return 'partially-compliant'
  }
  
  if (statusLower.includes('non compliant')) {
    return 'non-compliant'
  }
  
  if (statusLower.includes('not audited')) {
    return 'not-audited'
  }
  
  return 'not-audited'
}

function getComplianceStatusIcon(status) {
  if (!status) return 'fas fa-clock'
  
  const statusLower = status.toLowerCase()
  
  // Map numeric status codes to icons
  if (status === '0' || statusLower.includes('not started')) {
    return 'fas fa-clock'
  }
  
  if (status === '1' || statusLower.includes('in progress')) {
    return 'fas fa-exclamation-triangle'
  }
  
  if (status === '2' || statusLower.includes('completed')) {
    return 'fas fa-check-circle'
  }
  
  if (status === '3' || statusLower.includes('not applicable')) {
    return 'fas fa-times-circle'
  }
  
  if (statusLower.includes('fully compliant')) {
    return 'fas fa-check-circle'
  }
  
  if (statusLower.includes('partially compliant')) {
    return 'fas fa-exclamation-triangle'
  }
  
  if (statusLower.includes('non compliant')) {
    return 'fas fa-times-circle'
  }
  
  if (statusLower.includes('not audited')) {
    return 'fas fa-clock'
  }
  
  return 'fas fa-clock'
}

function getStatusText(status) {
  if (!status) return 'Not Audited'
  
  // Convert numeric status to text
  switch (status.toString()) {
    case '0':
      return 'Not Audited'
    case '1':
      return 'Partially Compliant'
    case '2':
      return 'Fully Compliant'
    case '3':
      return 'Non Compliant'
    default:
      return status // Return as-is if it's already text
  }
}

function handleAuditClick(auditId) {
  if (!auditId || auditId === 'N/A') return
  console.log('Navigating to audit details:', auditId)
  try {
    // Navigate to audit details/tasks page
    router.push(`/audit/${auditId}/tasks`)
  } catch (error) {
    console.error('Error navigating to audit details:', error)
    ElMessage({
      message: 'Error navigating to audit details. Please try again.',
      type: 'error',
      duration: 3000
    })
  }
}



function getCriticalityClass(criticality) {
  if (!criticality) return 'unknown'
  
  const criticalityLower = criticality.toLowerCase()
  
  if (criticalityLower.includes('high')) {
    return 'high'
  }
  
  if (criticalityLower.includes('medium')) {
    return 'medium'
  }
  
  if (criticalityLower.includes('low')) {
    return 'low'
  }
  
  return 'unknown'
}



function goBack() {
  router.back()
}

async function handleExport(format) {
  try {
    console.log(`Attempting export for compliances in ${format} format`)
    
    // Prepare export data (filtered compliances)
    const exportData = tableData.value;
    const payload = {
      export_format: format,
      compliance_data: exportData,
      user_id: 'default_user',
      file_name: 'compliance_management_export'
    };
    
    const response = await axios.post(API_ENDPOINTS.EXPORT_COMPLIANCE_MANAGEMENT, payload);
    const result = response.data;
    
    if (result.success && result.file_url && result.file_name) {
      // Try to open the file URL in a new tab, fallback to download if it fails
      try {
        const newWindow = window.open(result.file_url, '_blank');
        if (newWindow) {
          ElMessage({
            message: 'Export completed successfully! File opened in new tab.',
            type: 'success',
            duration: 3000
          })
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
          ElMessage({
            message: 'Export completed successfully! File downloaded.',
            type: 'success',
            duration: 3000
          })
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
        ElMessage({
          message: 'Export completed successfully! File downloaded.',
          type: 'success',
          duration: 3000
        })
        console.error(downloadErr);
      }
    } else {
      ElMessage({
        message: 'Export failed: ' + (result.error || 'Unknown error'),
        type: 'error',
        duration: 5000
      })
    }
  } catch (error) {
    console.error('Export error:', error)
    const errorMessage = error.response?.data?.message || error.message || 'Failed to export compliances'
    ElMessage({
      message: errorMessage,
      type: 'error',
      duration: 5000
    })
  }
}
</script>

<style scoped>
.audit-management-container {
  padding: 32px;
  width: calc(100% - 220px);
  margin: 0;
  margin-left: 220px;
  position: relative;
  box-sizing: border-box;
  background: #ffffff;
  min-height: 100vh;
}

/* Header Section Styles */
.header-section {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 32px;
  padding: 24px 0;
  border-bottom: 2px solid #f1f5f9;
}

.audit-management-container h1 {
  color: #1e293b;
  margin: 0;
  font-weight: 700;
  font-size: 2rem;
  position: relative;
}

.audit-management-container h1::after {
  content: '';
  position: absolute;
  bottom: -8px;
  left: 0;
  width: 60px;
  height: 3px;
  background: linear-gradient(90deg, #3b82f6, #8b5cf6);
  border-radius: 2px;
}

.header-actions {
  display: flex;
  align-items: center;
  gap: 20px;
}

.audit-management-container .error-message {
  background-color: #fee2e2;
  border: 1px solid #ef4444;
  color: #b91c1c;
  padding: 12px;
  border-radius: 6px;
  margin-bottom: 20px;
  display: flex;
  align-items: center;
  gap: 8px;
}

.audit-management-container .loading-container {
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 300px;
  width: 100%;
}

.professional-loader {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 24px;
  padding: 30px;
  background: #ffffff;
  border-radius: 12px;
  box-shadow: 0 10px 25px rgba(0, 0, 0, 0.08);
  max-width: 500px;
  width: 90%;
  animation: fadeIn 0.4s ease-out;
}

.loader-spinner {
  position: relative;
  width: 70px;
  height: 70px;
}

.spinner-ring {
  box-sizing: border-box;
  position: absolute;
  width: 100%;
  height: 100%;
  border: 4px solid #f0f0f0;
  border-top-color: #4f8cff;
  border-radius: 50%;
  animation: spinnerRotate 1.2s linear infinite;
}

.loader-text {
  text-align: center;
}

.loader-text h3 {
  margin: 0 0 10px 0;
  color: #344054;
  font-size: 1.2rem;
  font-weight: 600;
}

.loader-text p {
  margin: 0;
  color: #6c757d;
  font-size: 0.95rem;
  line-height: 1.5;
}

@keyframes spinnerRotate {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(10px); }
  to { opacity: 1; transform: translateY(0); }
}

.audit-management-container .content-wrapper {
  background: #ffffff;
  border-radius: 12px;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.05);
  padding: 32px;
  width: 100%;
  box-sizing: border-box;
  overflow: hidden;
  border: 1px solid #e2e8f0;
  margin-top: 32px;
}

/* Filter Section Styles */
.filter-section {
  background: #f8fafc;
  border-radius: 8px;
  padding: 24px;
  margin: 32px 0;
  border: 1px solid #e2e8f0;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
}

.filter-controls {
  display: flex;
  gap: 24px;
  align-items: flex-end;
  flex-wrap: nowrap;
  justify-content: flex-start;
  width: 100%;
}

.filter-group {
  display: flex;
  flex-direction: column;
  gap: 8px;
  min-width: 200px;
  flex: 0 0 auto;
}

.filter-group:last-child {
  margin-left: auto;
  min-width: auto;
  flex: 0 0 auto;
}

.filter-group label {
  font-size: 12px;
  font-weight: 600;
  color: #374151;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  margin-bottom: 4px;
}

.framework-select,
.status-select,
.category-select,
.business-unit-select {
  padding: 10px 12px;
  border: 1px solid #d1d5db;
  border-radius: 6px;
  background: #ffffff;
  color: #374151;
  font-size: 14px;
  font-weight: 500;
  outline: none;
  transition: all 0.2s ease;
  min-width: 200px;
}

.framework-select:hover,
.status-select:hover,
.category-select:hover,
.business-unit-select:hover {
  border-color: #9ca3af;
}

.framework-select:focus,
.status-select:focus,
.category-select:focus,
.business-unit-select:focus {
  border-color: #3b82f6;
  box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.1);
}

/* Data Summary Styles */
.data-summary {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 20px;
  margin-bottom: 32px;
  padding: 0;
  background: transparent;
  border: none;
  justify-content: stretch;
  box-shadow: none;
}

.summary-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 12px;
  padding: 24px 20px;
  border-radius: 8px;
  background: #ffffff;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
  border: 1px solid #e2e8f0;
  position: relative;
  overflow: hidden;
  transition: all 0.2s ease;
}

.summary-item::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 4px;
  background: #2d3748;
}

.summary-item:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
}

.summary-item:nth-child(1)::before {
  background: #2d3748;
}

.summary-item:nth-child(2)::before {
  background: #059669;
}

.summary-item:nth-child(3)::before {
  background: #d97706;
}

.summary-item:nth-child(4)::before {
  background: #dc2626;
}

.summary-item:nth-child(5)::before {
  background: #6b7280;
}

.summary-label {
  font-size: 12px;
  color: #6b7280;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 1px;
  text-align: center;
  line-height: 1.4;
}

.summary-value {
  font-size: 32px;
  font-weight: 700;
  color: #1a202c;
}

/* Export Section Styling */
.export-section {
  display: flex;
  align-items: center;
  gap: 12px;
  background: transparent;
  padding: 0;
  border: none;
  box-shadow: none;
  min-width: 200px;
}

.format-select {
  padding: 8px 12px;
  border: 1px solid #d1d5db;
  border-radius: 6px;
  background: #f8fafc;
  color: #374151;
  font-size: 14px;
  font-weight: 500;
  outline: none;
  min-width: 140px;
  height: 36px;
  transition: all 0.2s ease;
  cursor: pointer;
}

.format-select:hover {
  border-color: #9ca3af;
  background: #ffffff;
}

.format-select:focus {
  border-color: #3b82f6;
  box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.1);
  background: #ffffff;
}

/* Button Styles */
.btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  padding: 10px 16px;
  border-radius: 6px;
  font-size: 14px;
  font-weight: 600;
  text-decoration: none;
  border: none;
  cursor: pointer;
  transition: all 0.2s ease;
  min-height: 40px;
  white-space: nowrap;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.btn:focus {
  outline: none;
  box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.1);
}

.btn-primary {
  background: #10b981;
  color: white;
  border: 1px solid #10b981;
  min-width: 100px;
  height: 36px;
  font-weight: 600;
}

.btn-primary:hover {
  background:rgb(51, 117, 223);
  border-color:rgb(66, 155, 227);
  transform: translateY(-1px);
  box-shadow: 0 4px 6px rgba(16, 185, 129, 0.2);
}

.btn-secondary {
  background: #6b7280;
  color: white;
  border: 1px solid #6b7280;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  font-size: 13px;
}

.btn-secondary:hover {
  background: #4b5563;
  border-color: #4b5563;
  transform: translateY(-1px);
  box-shadow: 0 4px 6px rgba(107, 114, 128, 0.2);
}

.btn-outline {
  background: #ffffff;
  color: #374151;
  border: 1px solid #d1d5db;
  height: 36px;
  font-weight: 500;
}

.btn-outline:hover {
  background: #f9fafb;
  color: #1a202c;
  border-color: #9ca3af;
  transform: translateY(-1px);
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
}

.btn i {
  font-size: 14px;
}

.audit-management-container .audits-list-view {
  background-color: #ffffff;
  border-radius: 8px;
  border: 1px solid #e5e7eb;
  overflow: auto;
  margin-top: 20px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
  width: 100%;
}

.audit-management-container .no-data {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 40px;
  color: #6b7280;
  text-align: center;
}

.audit-management-container .no-data i {
  font-size: 2rem;
  margin-bottom: 12px;
}

.audit-management-container .audit-id-link,
.audit-management-container .audit-findings-link {
  color: #2563eb;
  text-decoration: none;
  font-weight: 500;
  transition: all 0.2s ease;
  display: inline-flex;
  align-items: center;
  gap: 4px;
  padding: 2px 4px;
  border-radius: 4px;
  background: rgba(37, 99, 235, 0.05);
}

.audit-management-container .audit-id-link:hover,
.audit-management-container .audit-findings-link:hover {
  color: #1d4ed8;
  background: rgba(37, 99, 235, 0.1);
  text-decoration: none;
  transform: translateY(-1px);
}

.audit-management-container .audit-id-link i,
.audit-management-container .audit-findings-link i {
  font-size: 12px;
  opacity: 0.8;
}

/* Status with Icon Styles */
.status-with-icon {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 6px 10px;
  border-radius: 6px;
  font-weight: 500;
  font-size: 0.875rem;
  white-space: nowrap;
}

.status-with-icon i {
  font-size: 14px;
  min-width: 14px;
  display: inline-block;
}

.status-with-icon.completed {
  background-color: #dcfce7;
  color: #15803d;
  border: 1px solid #bbf7d0;
}

.status-with-icon.completed i {
  color: #15803d;
}

.status-with-icon.rejected {
  background-color: #fee2e2;
  color: #dc2626;
  border: 1px solid #fecaca;
}

.status-with-icon.rejected i {
  color: #dc2626;
}

.status-with-icon.under-review {
  background-color: #fef3c7;
  color: #d97706;
  border: 1px solid #fed7aa;
}

.status-with-icon.under-review i {
  color: #d97706;
}

.status-with-icon.in-progress {
  background-color: #dbeafe;
  color: #2563eb;
  border: 1px solid #bfdbfe;
}

.status-with-icon.in-progress i {
  color: #2563eb;
}

.status-with-icon.unknown {
  background-color: #f1f5f9;
  color: #64748b;
  border: 1px solid #cbd5e1;
}

.status-with-icon.unknown i {
  color: #64748b;
}

.status-with-icon.not-started {
  background-color: #f3f4f6;
  color: #6b7280;
  border: 1px solid #d1d5db;
}

.status-with-icon.not-started i {
  color: #6b7280;
}

/* Compliance Status Classes */
.status-with-icon.fully-compliant {
  background-color: #dcfce7;
  color: #16a34a;
  border: 1px solid #bbf7d0;
}

.status-with-icon.fully-compliant i {
  color: #16a34a;
}

.status-with-icon.partially-compliant {
  background-color: #fef3c7;
  color: #d97706;
  border: 1px solid #fed7aa;
}

.status-with-icon.partially-compliant i {
  color: #d97706;
}

.status-with-icon.non-compliant {
  background-color: #fee2e2;
  color: #dc2626;
  border: 1px solid #fecaca;
}

.status-with-icon.non-compliant i {
  color: #dc2626;
}

.status-with-icon.not-audited {
  background-color: #f3f4f6;
  color: #6b7280;
  border: 1px solid #d1d5db;
}

.status-with-icon.not-audited i {
  color: #6b7280;
}

/* Criticality Badge Classes */
.criticality-badge {
  padding: 4px 8px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.criticality-badge.high {
  background-color: #fee2e2;
  color: #dc2626;
}

.criticality-badge.medium {
  background-color: #fef3c7;
  color: #d97706;
}

.criticality-badge.low {
  background-color: #dcfce7;
  color: #16a34a;
}

.criticality-badge.unknown {
  background-color: #f1f5f9;
  color: #64748b;
}

/* Responsive Design */
@media (max-width: 768px) {
  .audit-management-container {
    margin-left: 0;
    width: 100%;
    padding: 20px;
  }
  
  .header-section {
    flex-direction: column;
    align-items: flex-start;
    gap: 20px;
    padding: 20px 0;
  }
  
  .audit-management-container h1 {
    font-size: 2rem;
    margin: 0;
  }
  
  .header-actions {
    width: 100%;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 12px;
  }
  
  .export-section {
    flex: 1;
    justify-content: flex-start;
    min-width: 250px;
  }
  
  .format-select {
    min-width: 140px;
  }
  
  .filter-controls {
    flex-direction: column;
    gap: 16px;
    align-items: stretch;
  }
  
  .filter-group {
    min-width: 100%;
    flex: none;
  }
  
  .filter-group:last-child {
    margin-left: 0;
  }
  
  .framework-select,
  .status-select,
  .category-select,
  .business-unit-select {
    min-width: 100%;
  }
  
  .data-summary {
    grid-template-columns: 1fr;
    gap: 16px;
  }
  
  .summary-item {
    flex-direction: row;
    justify-content: space-between;
    align-items: center;
    padding: 20px;
    width: 100%;
  }
  
  .summary-value {
    font-size: 28px;
  }
  
  .content-wrapper {
    padding: 24px;
  }
}

@media (max-width: 640px) {
  .audit-management-container {
    padding: 16px;
  }
  
  .header-section {
    padding: 16px 0;
    gap: 16px;
  }
  
  .audit-management-container h1 {
    font-size: 1.8rem;
    margin: 0;
  }
  
  .header-actions {
    flex-direction: column;
    align-items: stretch;
    gap: 12px;
  }
  
  .export-section {
    flex-direction: column;
    gap: 8px;
    min-width: 100%;
  }
  
  .format-select,
  .btn {
    width: 100%;
  }
  
  .filter-section {
    padding: 20px;
  }
  
  .data-summary {
    gap: 12px;
  }
  
  .summary-item {
    padding: 16px;
  }
  
  .summary-value {
    font-size: 24px;
  }
}
</style>
