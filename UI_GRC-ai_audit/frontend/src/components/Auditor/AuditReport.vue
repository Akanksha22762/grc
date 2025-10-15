<template>
  <div class="audit-report-container">

    <h1 class="audit-report-title">Audit Report</h1>
    <div v-if="loading" class="loading-message">Loading audit reports...</div>
    <div v-else-if="error" class="error-message">{{ error }}</div>
    <DynamicTable
      v-else
      :title="'Audit Reports'"
      :data="audits"
      :columns="tableColumns"
      :unique-key="'AuditId'"
      :show-pagination="true"
      :default-page-size="10"
      :page-size-options="[5, 10, 20, 50]"
    >
      <template #cell-AuditId="{ value }">
        <span class="audit-id-text">{{ value }}</span>
      </template>
      <template #cell-SubPolicy="{ value }">
        <span>{{ value || '-' }}</span>
      </template>
      <template #cell-reports="{ row }">
        <div class="report-actions">
          <i class="fas fa-eye action-icon view-icon" @click="viewReport(row.AuditId)" title="View Report"></i>
                     <i class="fas fa-download action-icon download-icon" @click="downloadReport(row.AuditId)" title="Download DOCX Report"></i>
        </div>
      </template>
    </DynamicTable>


  </div>
</template>

<script>
import { ref, onMounted, computed } from 'vue';
import axios from 'axios';
import { useRouter } from 'vue-router';
import DynamicTable from '../DynamicTable.vue';
import { AccessUtils } from '@/utils/accessUtils';
import { API_ENDPOINTS } from '../../config/api.js';
import PopupService from '../../modules/popus/popupService.js';

export default {
  name: 'AuditReport',
  components: {
    DynamicTable
  },
  setup() {
    const audits = ref([]);
    const loading = ref(true);
    const error = ref(null);
    const downloadingVersion = ref(null);
    const router = useRouter();
    
    // Base URL for API calls
    // const API_BASE_URL = process.env.VUE_APP_API_URL || API_ENDPOINTS.API_BASE_URL;

    // Push notification sender
    const sendPushNotification = async (notificationData) => {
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
    };

    // Table columns configuration for main audit table
    const tableColumns = computed(() => [
      {
        key: 'AuditId',
        label: 'Audit ID',
        sortable: true,
        cellClass: 'audit-id-cell',
        slot: true
      },
      {
        key: 'Framework',
        label: 'Framework',
        sortable: true
      },
      {
        key: 'Policy',
        label: 'Policy',
        sortable: true
      },
      {
        key: 'SubPolicy',
        label: 'Sub Policy',
        sortable: true,
        slot: true
      },
      {
        key: 'Assigned',
        label: 'Assigned',
        sortable: true
      },
      {
        key: 'Auditor',
        label: 'Auditor',
        sortable: true
      },
      {
        key: 'Reviewer',
        label: 'Reviewer',
        sortable: true
      },
      {
        key: 'reports',
        label: 'Reports',
        sortable: false,
        cellClass: 'reports-cell',
        slot: true
      }
    ]);



    // Fetch all completed audits
    const fetchAudits = async () => {
      loading.value = true;
      error.value = null;
      
      try {
        const response = await axios.get(API_ENDPOINTS.AUDIT_REPORTS);
        audits.value = response.data.audits;
      } catch (err) {
        console.error('Error fetching audit reports:', err);
        // Handle access denied errors
        if (AccessUtils.handleApiError(err, 'audit reports access')) {
          error.value = 'Access denied';
        } else {
          error.value = 'Failed to load audit reports. Please try again later.';
        }
      } finally {
        loading.value = false;
      }
    };



    // View report in TaskView
    const viewReport = (auditId) => {
      console.log(`Viewing report for audit ${auditId}`);
      // Store audit ID in localStorage for TaskView to use
      localStorage.setItem('current_audit_id', auditId);
      
      // Navigate to TaskView with this audit ID and specify we're coming from reports
      router.push(`/audit/${auditId}/tasks?from=reports`);
    };



    // Download audit report by generating it
    const downloadReport = async (auditId) => {
      try {
        downloadingVersion.value = auditId;
        
        console.log(`Generating and downloading report for audit ${auditId}`);
        
        // Show loading message
        console.log('Generating audit report...');
        
        // Call the generate audit report endpoint
        const response = await axios.get(`${API_ENDPOINTS.GENERATE_AUDIT_REPORT(auditId)}`, {
          responseType: 'blob',
          timeout: 30000 // 30 second timeout
        });
        
        // Create blob from response
        const blob = new Blob([response.data], {
          type: 'application/vnd.openxmlformats-officedocument.wordprocessingml.document'
        });
        
        // Create download link
        const url = window.URL.createObjectURL(blob);
        const link = document.createElement('a');
        link.href = url;
        link.download = `audit_report_${auditId}.docx`;
        link.target = '_blank';
        
        // Trigger download
        document.body.appendChild(link);
        link.click();
        document.body.removeChild(link);
        
        // Clean up
        window.URL.revokeObjectURL(url);
        
        console.log(`Report downloaded successfully for audit ${auditId}`);
        
        // Show success message
        PopupService.success(`Audit report for ID ${auditId} downloaded successfully`);
        
        // Send push notification about successful download
        sendPushNotification({
          title: 'Audit Report Downloaded',
          message: `Audit report for Audit ID ${auditId} has been downloaded successfully.`,
          category: 'audit',
          priority: 'medium',
          user_id: 'default_user'
        });
        
      } catch (err) {
        console.error(`Error downloading report for audit ${auditId}:`, err);
        
        // Handle specific error cases
        if (err.response) {
          if (err.response.status === 404) {
            PopupService.error(`No audit found with ID ${auditId}`);
          } else if (err.response.status === 403) {
            PopupService.error('Access denied. You do not have permission to download this report.');
          } else if (err.response.status === 500) {
            PopupService.error('Server error occurred while generating the report. Please try again later.');
          } else {
            PopupService.error(`Error downloading report: ${err.response.status} - ${err.response.statusText}`);
          }
        } else if (err.code === 'ECONNABORTED') {
          PopupService.error('Request timed out. The report generation is taking longer than expected.');
        } else {
          PopupService.error(`Error downloading report: ${err.message || 'Unknown error'}`);
        }
        
        // Send push notification about download error
        sendPushNotification({
          title: 'Audit Report Download Error',
          message: `Error occurred while downloading report for Audit ID ${auditId}.`,
          category: 'audit',
          priority: 'high',
          user_id: 'default_user'
        });
        
      } finally {
        // Reset the downloading state
        downloadingVersion.value = null;
      }
    };



    // Load audits when component is mounted
    onMounted(fetchAudits);

    return { 
      audits, 
      loading,
      error,
      downloadingVersion,
      tableColumns,
      viewReport,
      downloadReport,
      sendPushNotification
    };
  }
}
</script>

<style scoped>
.audit-report-container {
  margin-left: 280px;
  min-height: 100vh;
  max-width: calc(100vw - 280px);
  width: 100%;
  color: var(--text-primary, #334155);
  box-sizing: border-box;
  overflow-x: auto;
  font-family: var(--font-family-primary, 'Gill Sans', 'Gill Sans MT', Calibri, 'Trebuchet MS', sans-serif);
}

.audit-report-title {
  font-size: 2.2rem;
  font-weight: 700;
  color: var(--form-header-text, var(--card-view-title-color, var(--text-primary)));
  margin-bottom: 28px;
  margin-top: 8px;
  letter-spacing: 0.01em;
  position: relative;
  display: inline-block;
  padding-bottom: 6px;
  background: transparent;
  font-family: var(--font-family-primary);
}
.audit-report-title::after {
  content: '';
  display: block;
  margin-top: 4px;
  margin-left: 0;
  height: 4px;
  width: 25%;
  background: var(--primary-color, #4f7cff);
  border-radius: 2px;
}

/* Table Container Styling */
.audit-report-container .dynamic-table-container {
  max-width: 97%;
  overflow-x: auto;
  position: relative;
  z-index: 1;
}

.audit-report-container .table-wrapper {
  width: 100%;
  overflow-x: auto;
}

.audit-report-container .dynamic-table {
  width: 100%;
  min-width: 100%;
  table-layout: fixed;
}

/* Ensure table columns are properly distributed */
.audit-report-container .dynamic-table th,
.audit-report-container .dynamic-table td {
  white-space: normal;
  overflow: visible;
  text-overflow: clip;
  padding: 16px 8px;
  word-wrap: break-word;
  overflow-wrap: break-word;
  vertical-align: top;
  min-height: 60px;
}

/* Make specific columns take appropriate width */
.audit-report-container .audit-id-cell {
  min-width: 100px;
  max-width: 120px;
}

.audit-report-container .reports-cell {
  min-width: 120px;
  max-width: 140px;
  position: relative;
  z-index: 9996;
}

/* Special handling for subpolicy column - display full text like policy column */
.audit-report-container .dynamic-table td:nth-child(4) {
  position: relative;
}

.audit-report-container .dynamic-table td:nth-child(4) span {
  display: block;
  overflow: visible;
  text-overflow: clip;
  white-space: normal;
  word-wrap: break-word;
  overflow-wrap: break-word;
  line-height: 1.4;
}

.audit-report-container .dynamic-table th:nth-child(1),
.audit-report-container .dynamic-table td:nth-child(1) {
  min-width: 100px;
  max-width: 120px;
}

.audit-report-container .dynamic-table th:nth-child(2),
.audit-report-container .dynamic-table td:nth-child(2) {
  min-width: 120px;
}

.audit-report-container .dynamic-table th:nth-child(3),
.audit-report-container .dynamic-table td:nth-child(3) {
  min-width: 180px;
  max-width: 220px;
}

.audit-report-container .dynamic-table th:nth-child(4),
.audit-report-container .dynamic-table td:nth-child(4) {
  min-width: 250px;
  max-width: 300px;
}

.audit-report-container .dynamic-table th:nth-child(5),
.audit-report-container .dynamic-table td:nth-child(5) {
  min-width: 140px;
  max-width: 180px;
}

.audit-report-container .dynamic-table th:nth-child(6),
.audit-report-container .dynamic-table td:nth-child(6) {
  min-width: 100px;
}

.audit-report-container .dynamic-table th:nth-child(7),
.audit-report-container .dynamic-table td:nth-child(7) {
  min-width: 100px;
}

.audit-report-container .dynamic-table th:nth-child(8),
.audit-report-container .dynamic-table td:nth-child(8) {
  min-width: 120px;
  max-width: 140px;
}

.audit-id-text {
  color: var(--text-primary, #334155);
  font-weight: 600;
}

.report-actions {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  position: relative;
  z-index: 10;
}

.action-icon {
  cursor: pointer;
  font-size: 1.3em;
  color: #475569;
  transition: color 0.2s;
  padding: 4px;
  border-radius: 4px;
}

.action-icon:hover {
  color: #d32f2f;
}

.view-icon:hover {
  color: #2196F3;
}

.download-icon:hover {
  color: #4CAF50;
}



.loading-message, 
.error-message, 
.no-data-message {
  text-align: center;
  margin: 20px 0;
  padding: 15px;
  border-radius: 8px;
  font-size: 14px;
}

.loading-message {
  background-color: #e3f2fd;
  color: #1565c0;
}

.error-message {
  background-color: #ffebee;
  color: #c62828;
}

.no-data-message {
  background-color: #fff8e1;
  color: #ff8f00;
}



.audit-report-header {
  display: flex;
  align-items: center;
  gap: 12px;
  color: #334155;
  font-size: 1.8rem;
  margin-bottom: 1.5rem;
}

.audit-report-header i {
  color: #4f7cff;
  font-size: 1.6rem;
}

@media screen and (max-width: 1400px) {
  .audit-report-container {
    padding: 16px;
    max-width: calc(100vw - 280px);
  }
  
  .audit-report-container .dynamic-table-container {
    width: 100%;
    overflow-x: auto;
  }
}

@media screen and (max-width: 1200px) {
  .audit-report-container {
    padding: 12px;
    max-width: calc(100vw - 280px);
  }
  
  .audit-report-container .dynamic-table-container {
    width: 100%;
    overflow-x: auto;
  }
}

@media screen and (max-width: 700px) {
  .audit-report-container {
    margin-left: 0;
    padding: 10px;
    max-width: 100vw;
    width: 100%;
  }
  
  .audit-report-container .dynamic-table-container {
    width: 100%;
    overflow-x: auto;
  }
  
  .report-actions {
    flex-direction: column;
    gap: 4px;
  }
}


</style> 