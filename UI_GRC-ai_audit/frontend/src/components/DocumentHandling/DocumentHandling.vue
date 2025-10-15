<template>
  <div class="document-handling-container">
    <div class="page-header">
      <h1 class="page-title">
        <i class="fas fa-file-alt"></i>
        Document Handling
      </h1>
      <p class="page-subtitle">Manage and view all uploaded documents across modules</p>
    </div>

    <!-- Module Tabs -->
    <div class="module-tabs">
      <button 
        v-for="module in modules" 
        :key="module.id"
        @click="activeModule = module.id"
        :class="['tab-button', { active: activeModule === module.id }]"
      >
        <i :class="module.icon"></i>
        {{ module.name }}
        <span class="document-count">({{ getDocumentCount(module.id) }})</span>
      </button>
    </div>

    <!-- Document List -->
    <div class="document-list-container">
      <div class="list-header">
        <h2>{{ getActiveModuleName() }} Documents</h2>
        <div class="list-actions">
          <div class="search-box">
            <i class="fas fa-search"></i>
            <input 
              v-model="searchQuery" 
              type="text" 
              placeholder="Search documents..."
              class="search-input"
            />
          </div>
          <div class="filter-dropdown">
            <select v-model="selectedFilter" class="filter-select">
              <option value="all">All Documents</option>
              <option value="pdf">PDF Files</option>
              <option value="doc">DOC Files</option>
              <option value="xlsx">Excel Files</option>
              <option value="csv">CSV Files</option>
            </select>
          </div>
        </div>
      </div>

      <div class="document-table">
        <div class="table-header">
          <div class="header-cell name-cell">Document Name</div>
          <div class="header-cell time-cell">Upload Time</div>
          <div class="header-cell person-cell">Uploaded By</div>
          <div class="header-cell module-cell">Module</div>
        </div>

        <div class="table-body">
          <div 
            v-for="document in filteredDocuments" 
            :key="document.id"
            class="table-row"
          >
            <div class="table-cell name-cell">
              <div class="document-info" @click="openDocument(document)">
                <i :class="getFileIcon(document.fileType)" class="file-icon"></i>
                <span class="document-name">{{ document.name }}</span>
              </div>
            </div>
            <div class="table-cell time-cell">
              <span class="upload-time">{{ formatDate(document.uploadTime) }}</span>
            </div>
            <div class="table-cell person-cell">
              <div class="user-info">
                <i class="fas fa-user-circle user-icon"></i>
                <span class="user-name">{{ document.uploadedBy }}</span>
              </div>
            </div>
            <div class="table-cell module-cell">
              <span class="module-badge" :class="document.module">
                {{ document.module }}
              </span>
            </div>
          </div>
        </div>

        <!-- Empty State -->
        <div v-if="filteredDocuments.length === 0" class="empty-state">
          <i class="fas fa-file-alt empty-icon"></i>
          <h3>No documents found</h3>
          <p>No documents match your current search criteria.</p>
        </div>
      </div>
    </div>

    <!-- Document Details Modal -->
    <div v-if="showModal" class="modal-overlay" @click="closeModal">
      <div class="modal-content" @click.stop>
        <div class="modal-header">
          <h3>Document Details</h3>
          <button @click="closeModal" class="close-btn">
            <i class="fas fa-times"></i>
          </button>
        </div>
        <div class="modal-body" v-if="selectedDocument">
          <div class="detail-row">
            <label>Document Name:</label>
            <span>{{ selectedDocument.name }}</span>
          </div>
          <div class="detail-row">
            <label>File Type:</label>
            <span>{{ selectedDocument.fileType.toUpperCase() }}</span>
          </div>
          <div class="detail-row">
            <label>File Size:</label>
            <span>{{ selectedDocument.fileSize }}</span>
          </div>
          <div class="detail-row">
            <label>Uploaded By:</label>
            <span>{{ selectedDocument.uploadedBy }}</span>
          </div>
          <div class="detail-row">
            <label>Upload Time:</label>
            <span>{{ formatDate(selectedDocument.uploadTime) }}</span>
          </div>
          <div class="detail-row">
            <label>Module:</label>
            <span class="module-badge" :class="selectedDocument.module">
              {{ selectedDocument.module }}
            </span>
          </div>
          <div class="detail-row">
            <label>Description:</label>
            <span>{{ selectedDocument.description || 'No description available' }}</span>
          </div>
        </div>
        <div class="modal-footer">
          <button @click="openDocument(selectedDocument)" class="btn btn-primary">
            <i class="fas fa-eye"></i> View Document
          </button>
          <button @click="downloadDocument(selectedDocument)" class="btn btn-secondary">
            <i class="fas fa-download"></i> Download
          </button>
          <button @click="closeModal" class="btn btn-cancel">Close</button>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed, onMounted } from 'vue'
import './DocumentHandling.css'

export default {
  name: 'DocumentHandling',
  setup() {
    const activeModule = ref('all')
    const searchQuery = ref('')
    const selectedFilter = ref('all')
    const showModal = ref(false)
    const selectedDocument = ref(null)

    // Module definitions
    const modules = ref([
      { id: 'all', name: 'All Documents', icon: 'fas fa-folder-open' },
      { id: 'policy', name: 'Policy', icon: 'fas fa-file-alt' },
      { id: 'audit', name: 'Audit', icon: 'fas fa-clipboard-check' },
      { id: 'incident', name: 'Incident', icon: 'fas fa-exclamation-circle' },
      { id: 'risk', name: 'Risk', icon: 'fas fa-exclamation-triangle' }
    ])

    // Static document data
    const documents = ref([
      // Policy Documents
      {
        id: 1,
        name: 'NIST SP 800-53 Revision 5 Security Controls Framework (1).pdf',
        fileType: 'pdf',
        fileSize: '2.5 MB',
        uploadTime: '2024-01-15T10:30:00Z',
        uploadedBy: 'John Smith',
        module: 'policy',
        s3Url: 'https://policy-checklist.s3.us-east-1.amazonaws.com/NIST+SP+800-53+Revision+5+Security+Controls+Framework+(1).pdf',
        description: 'NIST SP 800-53 Revision 5 Security Controls Framework'
      },
      {
        id: 2,
        name: 'ISO 27001 Information Security Management System Compliance Framework.pdf',
        fileType: 'pdf',
        fileSize: '1.8 MB',
        uploadTime: '2024-01-14T14:20:00Z',
        uploadedBy: 'Sarah Johnson',
        module: 'policy',
        s3Url: 'https://policy-checklist.s3.us-east-1.amazonaws.com/ISO+27001+Information+Security+Management+System+Compliance+Framework.pdf',
        description: 'ISO 27001 Information Security Management System'
      },
      {
        id: 3,
        name: 'Security Policy.docx',
        fileType: 'doc',
        fileSize: '850 KB',
        uploadTime: '2024-01-13T09:15:00Z',
        uploadedBy: 'Mike Wilson',
        module: 'policy',
        s3Url: 'https://policy-checklist.s3.us-east-1.amazonaws.com/Security+Policy.docx',
        description: 'Template for creating security policies'
      },

      // Audit Documents
      {
        id: 4,
        name: 'Q1 2024 Audit Report.pdf',
        fileType: 'pdf',
        fileSize: '3.2 MB',
        uploadTime: '2024-01-12T16:45:00Z',
        uploadedBy: 'Lisa Chen',
        module: 'audit',
        s3Url: 'https://policy-checklist.s3.us-east-1.amazonaws.com/Q1+2024+Audit+Report.pdf',
        description: 'Quarterly audit report for Q1 2024'
      },
      {
        id: 5,
        name: 'Compliance_Checklist.csv',
        fileType: 'csv',
        fileSize: '450 KB',
        uploadTime: '2024-01-11T11:30:00Z',
        uploadedBy: 'David Brown',
        module: 'audit',
        s3Url: 'https://policy-checklist.s3.us-east-1.amazonaws.com/Compliance_Checklist.csv',
        description: 'Comprehensive compliance checklist'
      },
      {
        id: 6,
        name: 'Internal Audit Findings and Recommendations Report.pdf',
        fileType: 'pdf',
        fileSize: '1.9 MB',
        uploadTime: '2024-01-10T13:20:00Z',
        uploadedBy: 'Emma Davis',
        module: 'audit',
        s3Url: 'https://policy-checklist.s3.us-east-1.amazonaws.com/Internal+Audit+Findings+and+Recommendations+Report.pdf',
        description: 'Internal audit findings and recommendations'
      },

      // Incident Documents
      {
        id: 7,
        name: 'Data Breach Incident Investigation Report.pdf',
        fileType: 'pdf',
        fileSize: '2.1 MB',
        uploadTime: '2024-01-09T08:45:00Z',
        uploadedBy: 'Alex Rodriguez',
        module: 'incident',
        s3Url: 'https://policy-checklist.s3.us-east-1.amazonaws.com/Data+Breach+Incident+Investigation+Report.pdf',
        description: 'Data breach incident investigation report'
      },
      {
        id: 8,
        name: 'Incident Response and Recovery Plan.pdf',
        fileType: 'pdf',
        fileSize: '1.2 MB',
        uploadTime: '2024-01-08T15:10:00Z',
        uploadedBy: 'Rachel Green',
        module: 'incident',
        s3Url: 'https://policy-checklist.s3.us-east-1.amazonaws.com/Incident+Response+and+Recovery+Plan.pdf',
        description: 'Incident response and recovery plan'
      },
      {
        id: 9,
        name: 'Security_Incident_Log.csv',
        fileType: 'csv',
        fileSize: '320 KB',
        uploadTime: '2024-01-07T12:30:00Z',
        uploadedBy: 'Tom Anderson',
        module: 'incident',
        s3Url: 'https://policy-checklist.s3.us-east-1.amazonaws.com/Security_Incident_Log.csv',
        description: 'Security incident tracking log'
      },

      // Risk Documents
      {
        id: 10,
        name: 'Risk_Assessment_Matrix.csv',
        fileType: 'csv',
        fileSize: '680 KB',
        uploadTime: '2024-01-06T10:15:00Z',
        uploadedBy: 'Jennifer Lee',
        module: 'risk',
        s3Url: 'https://policy-checklist.s3.us-east-1.amazonaws.com/Risk_Assessment_Matrix.csv',
        description: 'Risk assessment and scoring matrix'
      },
      {
        id: 11,
        name: 'Risk Register 2024.pdf',
        fileType: 'pdf',
        fileSize: '2.8 MB',
        uploadTime: '2024-01-05T14:25:00Z',
        uploadedBy: 'Chris Thompson',
        module: 'risk',
        s3Url: 'https://policy-checklist.s3.us-east-1.amazonaws.com/Risk+Register+2024.pdf',
        description: 'Comprehensive risk register for 2024'
      },
      {
        id: 12,
        name: 'Business Continuity and Disaster Recovery Plan.pdf',
        fileType: 'pdf',
        fileSize: '4.1 MB',
        uploadTime: '2024-01-04T16:40:00Z',
        uploadedBy: 'Maria Garcia',
        module: 'risk',
        s3Url: 'https://policy-checklist.s3.us-east-1.amazonaws.com/Business+Continuity+and+Disaster+Recovery+Plan.pdf',
        description: 'Business continuity and disaster recovery plan'
      }
    ])

    // Computed properties
    const filteredDocuments = computed(() => {
      let filtered = documents.value

      // Filter by module
      if (activeModule.value !== 'all') {
        filtered = filtered.filter(doc => doc.module === activeModule.value)
      }

      // Filter by search query
      if (searchQuery.value) {
        const query = searchQuery.value.toLowerCase()
        filtered = filtered.filter(doc => 
          doc.name.toLowerCase().includes(query) ||
          doc.uploadedBy.toLowerCase().includes(query) ||
          doc.description?.toLowerCase().includes(query)
        )
      }

      // Filter by file type
      if (selectedFilter.value !== 'all') {
        filtered = filtered.filter(doc => doc.fileType === selectedFilter.value)
      }

      return filtered
    })

    // Methods
    const getDocumentCount = (moduleId) => {
      if (moduleId === 'all') {
        return documents.value.length
      }
      return documents.value.filter(doc => doc.module === moduleId).length
    }

    const getActiveModuleName = () => {
      const module = modules.value.find(m => m.id === activeModule.value)
      return module ? module.name : 'All Documents'
    }

    const getFileIcon = (fileType) => {
      const icons = {
        pdf: 'fas fa-file-pdf',
        doc: 'fas fa-file-word',
        docx: 'fas fa-file-word',
        xlsx: 'fas fa-file-excel',
        xls: 'fas fa-file-excel',
        csv: 'fas fa-file-csv',
        txt: 'fas fa-file-alt',
        jpg: 'fas fa-file-image',
        png: 'fas fa-file-image'
      }
      return icons[fileType] || 'fas fa-file'
    }

    const formatDate = (dateString) => {
      const date = new Date(dateString)
      return date.toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'short',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
      })
    }

    const openDocument = (document) => {
      // Open document in new tab
      window.open(document.s3Url, '_blank')
    }

    const downloadDocument = (document) => {
      // Create a temporary link to download the document
      const link = document.createElement('a')
      link.href = document.s3Url
      link.download = document.name
      link.target = '_blank'
      document.body.appendChild(link)
      link.click()
      document.body.removeChild(link)
    }

    const showDocumentDetails = (document) => {
      selectedDocument.value = document
      showModal.value = true
    }

    const closeModal = () => {
      showModal.value = false
      selectedDocument.value = null
    }

    onMounted(() => {
      console.log('Document Handling component mounted')
    })

    return {
      activeModule,
      searchQuery,
      selectedFilter,
      showModal,
      selectedDocument,
      modules,
      documents,
      filteredDocuments,
      getDocumentCount,
      getActiveModuleName,
      getFileIcon,
      formatDate,
      openDocument,
      downloadDocument,
      showDocumentDetails,
      closeModal
    }
  }
}
</script>
