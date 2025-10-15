<template>
  <div class="enhanced-ai-audit-upload">
    <!-- Header -->
    <div class="upload-header">
      <h2>AI-Powered Audit Document Upload</h2>
      <p>Upload documents for intelligent compliance analysis and mapping</p>
    </div>

    <!-- Framework Selection -->
    <div class="framework-selection">
      <h3>Select Compliance Framework</h3>
      <div class="framework-grid">
        <div 
          v-for="framework in frameworks" 
          :key="framework.id"
          class="framework-card"
          :class="{ selected: selectedFramework?.id === framework.id }"
          @click="selectFramework(framework)"
        >
          <div class="framework-icon">
            <i :class="getFrameworkIcon(framework.category)"></i>
          </div>
          <h4>{{ framework.name }}</h4>
          <p>{{ framework.category }}</p>
          <div class="framework-stats">
            <span>{{ framework.policy_count }} Policies</span>
            <span>{{ framework.compliance_count }} Controls</span>
          </div>
        </div>
      </div>
    </div>

    <!-- Policy/SubPolicy Selection -->
    <div v-if="selectedFramework" class="policy-selection">
      <h3>Select Policy & Sub-Policy</h3>
      <div class="selection-row">
        <div class="dropdown-group">
          <label>Policy</label>
          <select v-model="selectedPolicyId" @change="onPolicyChange" class="form-control">
            <option value="">Select Policy</option>
            <option v-for="policy in policies" :key="policy.id" :value="policy.id">
              {{ policy.name }}
            </option>
          </select>
        </div>
        
        <div class="dropdown-group">
          <label>Sub-Policy</label>
          <select v-model="selectedSubPolicyId" @change="onSubPolicyChange" class="form-control">
            <option value="">Select Sub-Policy</option>
            <option v-for="subpolicy in subpolicies" :key="subpolicy.id" :value="subpolicy.id">
              {{ subpolicy.name }}
            </option>
          </select>
        </div>
      </div>
    </div>

    <!-- Document Upload Area -->
    <div class="document-upload">
      <h3>Upload Documents</h3>
      <div class="upload-area" 
           :class="{ 'dragover': isDragOver, 'uploading': isUploading }"
           @click="triggerFileUpload"
           @dragover.prevent="handleDragOver"
           @dragleave.prevent="handleDragLeave"
           @drop.prevent="handleDrop">
        
        <input 
          ref="fileInput" 
          type="file" 
          multiple 
          @change="handleFileSelect" 
          accept=".pdf,.doc,.docx,.xls,.xlsx,.ppt,.pptx,.txt,.csv,.json,.jpg,.jpeg,.png"
          style="display: none;"
        >
        
        <div class="upload-content">
          <i class="fas fa-cloud-upload-alt upload-icon"></i>
          <h4>Drop files here or click to browse</h4>
          <p>Supported formats: PDF, DOC, DOCX, XLS, XLSX, PPT, PPTX, TXT, CSV, JSON, JPG, PNG</p>
          <p class="file-limit">Maximum file size: 100MB per file</p>
        </div>
      </div>

      <!-- Selected Files -->
      <div v-if="selectedFiles.length > 0" class="selected-files">
        <h4>Selected Files ({{ selectedFiles.length }})</h4>
        <div class="file-list">
          <div v-for="(file, index) in selectedFiles" :key="index" class="file-item">
            <div class="file-info">
              <i :class="getFileIcon(file.type)"></i>
              <span class="file-name">{{ file.name }}</span>
              <span class="file-size">{{ formatFileSize(file.size) }}</span>
            </div>
            <div class="file-actions">
              <button @click="removeFile(index)" class="btn-remove">
                <i class="fas fa-times"></i>
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- External Integrations -->
    <div class="external-integrations">
      <h3>External Data Sources</h3>
      <div class="integration-grid">
        <div class="integration-card" @click="openJiraIntegration">
          <i class="fab fa-jira integration-icon"></i>
          <h4>Jira</h4>
          <p>Import compliance tickets and issues</p>
          <div class="integration-status" :class="jiraStatus">
            {{ jiraStatusText }}
          </div>
        </div>
        
        <div class="integration-card" @click="openLog360Integration">
          <i class="fas fa-chart-line integration-icon"></i>
          <h4>Log 360</h4>
          <p>Import security logs and reports</p>
          <div class="integration-status" :class="log360Status">
            {{ log360StatusText }}
          </div>
        </div>
        
        <div class="integration-card" @click="openTeamsIntegration">
          <i class="fab fa-microsoft integration-icon"></i>
          <h4>Microsoft Teams</h4>
          <p>Import meeting notes and discussions</p>
          <div class="integration-status" :class="teamsStatus">
            {{ teamsStatusText }}
          </div>
        </div>
      </div>
    </div>

    <!-- AI Processing Options -->
    <div class="ai-processing-options">
      <h3>AI Processing Options</h3>
      <div class="options-grid">
        <div class="option-card">
          <input type="checkbox" id="compliance-mapping" v-model="processingOptions.complianceMapping">
          <label for="compliance-mapping">
            <i class="fas fa-link"></i>
            <span>Compliance Mapping</span>
            <p>Automatically map documents to compliance requirements</p>
          </label>
        </div>
        
        <div class="option-card">
          <input type="checkbox" id="risk-assessment" v-model="processingOptions.riskAssessment">
          <label for="risk-assessment">
            <i class="fas fa-exclamation-triangle"></i>
            <span>Risk Assessment</span>
            <p>Analyze documents for risk indicators and vulnerabilities</p>
          </label>
        </div>
        
        <div class="option-card">
          <input type="checkbox" id="recommendations" v-model="processingOptions.recommendations">
          <label for="recommendations">
            <i class="fas fa-lightbulb"></i>
            <span>AI Recommendations</span>
            <p>Generate intelligent recommendations for improvement</p>
          </label>
        </div>
        
        <div class="option-card">
          <input type="checkbox" id="real-time" v-model="processingOptions.realTime">
          <label for="real-time">
            <i class="fas fa-bolt"></i>
            <span>Real-time Processing</span>
            <p>Process documents immediately with background AI</p>
          </label>
        </div>
      </div>
    </div>

    <!-- Upload Progress -->
    <div v-if="isUploading" class="upload-progress">
      <h4>Processing Documents with AI</h4>
      <div class="progress-bar">
        <div class="progress-fill" :style="{ width: uploadProgress + '%' }"></div>
      </div>
      <p>{{ uploadStatus }}</p>
      <div class="processing-details">
        <div v-for="task in processingTasks" :key="task.id" class="task-item">
          <i :class="getTaskIcon(task.status)"></i>
          <span>{{ task.name }}</span>
          <span class="task-status">{{ task.status }}</span>
        </div>
      </div>
    </div>

    <!-- Results Preview -->
    <div v-if="processingResults.length > 0" class="results-preview">
      <h3>AI Processing Results</h3>
      <div class="results-grid">
        <div v-for="result in processingResults" :key="result.document_id" class="result-card">
          <div class="result-header">
            <h4>{{ result.document_name }}</h4>
            <div class="result-status" :class="result.status">
              {{ result.status }}
            </div>
          </div>
          
          <div class="result-content">
            <div class="compliance-score">
              <span class="score-label">Compliance Score:</span>
              <span class="score-value" :class="getScoreClass(result.compliance_score)">
                {{ result.compliance_score }}%
              </span>
            </div>
            
            <div class="risk-level">
              <span class="risk-label">Risk Level:</span>
              <span class="risk-value" :class="result.risk_level">
                {{ result.risk_level }}
              </span>
            </div>
            
            <div class="mappings-count">
              <span class="mappings-label">Compliance Mappings:</span>
              <span class="mappings-value">{{ result.mappings_count }}</span>
            </div>
          </div>
          
          <div class="result-actions">
            <button @click="viewDetails(result)" class="btn-view">
              <i class="fas fa-eye"></i> View Details
            </button>
            <button @click="downloadReport(result)" class="btn-download">
              <i class="fas fa-download"></i> Download Report
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- Action Buttons -->
    <div class="action-buttons">
      <button @click="startProcessing" 
              :disabled="!canStartProcessing" 
              class="btn-primary">
        <i class="fas fa-play"></i>
        Start AI Processing
      </button>
      
      <button @click="clearAll" class="btn-secondary">
        <i class="fas fa-trash"></i>
        Clear All
      </button>
      
      <button @click="saveDraft" class="btn-outline">
        <i class="fas fa-save"></i>
        Save Draft
      </button>
    </div>
  </div>
</template>

<script>
import axios from 'axios'

export default {
  name: 'EnhancedAIAuditUpload',
  data() {
    return {
      // Framework and Policy Selection
      frameworks: [],
      selectedFramework: null,
      policies: [],
      subpolicies: [],
      selectedPolicyId: '',
      selectedSubPolicyId: '',
      
      // File Upload
      selectedFiles: [],
      isDragOver: false,
      isUploading: false,
      uploadProgress: 0,
      uploadStatus: '',
      
      // Processing Options
      processingOptions: {
        complianceMapping: true,
        riskAssessment: true,
        recommendations: true,
        realTime: false
      },
      
      // Processing Tasks
      processingTasks: [],
      
      // Results
      processingResults: [],
      
      // External Integrations
      jiraStatus: 'disconnected',
      log360Status: 'disconnected',
      teamsStatus: 'disconnected',
      
      // API endpoints
      apiEndpoints: {
        frameworks: '/api/compliance/frameworks/',
        policies: '/api/compliance/policies/',
        subpolicies: '/api/compliance/subpolicies/',
        upload: '/api/audit/upload/',
        process: '/api/audit/process/',
        status: '/api/audit/status/',
        jira: '/api/integrations/jira/',
        log360: '/api/integrations/log360/',
        teams: '/api/integrations/teams/'
      }
    }
  },
  
  computed: {
    canStartProcessing() {
      return this.selectedFiles.length > 0 && 
             (this.selectedFramework || this.selectedPolicyId) &&
             !this.isUploading
    },
    
    jiraStatusText() {
      return this.jiraStatus === 'connected' ? 'Connected' : 'Disconnected'
    },
    
    log360StatusText() {
      return this.log360Status === 'connected' ? 'Connected' : 'Disconnected'
    },
    
    teamsStatusText() {
      return this.teamsStatus === 'connected' ? 'Connected' : 'Disconnected'
    }
  },
  
  async mounted() {
    await this.loadFrameworks()
    await this.checkIntegrationStatus()
  },
  
  methods: {
    // Framework and Policy Management
    async loadFrameworks() {
      try {
        const response = await axios.get(this.apiEndpoints.frameworks)
        this.frameworks = response.data.map(fw => ({
          ...fw,
          policy_count: fw.policies?.length || 0,
          compliance_count: fw.compliances?.length || 0
        }))
      } catch (error) {
        console.error('Error loading frameworks:', error)
      }
    },
    
    selectFramework(framework) {
      this.selectedFramework = framework
      this.loadPolicies(framework.id)
    },
    
    async loadPolicies(frameworkId) {
      try {
        const response = await axios.get(this.apiEndpoints.policies, {
          params: { framework_id: frameworkId }
        })
        this.policies = response.data
        this.subpolicies = []
        this.selectedPolicyId = ''
        this.selectedSubPolicyId = ''
      } catch (error) {
        console.error('Error loading policies:', error)
      }
    },
    
    async onPolicyChange() {
      if (this.selectedPolicyId) {
        await this.loadSubPolicies(this.selectedPolicyId)
      } else {
        this.subpolicies = []
        this.selectedSubPolicyId = ''
      }
    },
    
    async loadSubPolicies(policyId) {
      try {
        const response = await axios.get(this.apiEndpoints.subpolicies, {
          params: { policy_id: policyId }
        })
        this.subpolicies = response.data
        this.selectedSubPolicyId = ''
      } catch (error) {
        console.error('Error loading subpolicies:', error)
      }
    },
    
    onSubPolicyChange() {
      // Handle subpolicy change if needed
    },
    
    // File Upload Management
    triggerFileUpload() {
      this.$refs.fileInput.click()
    },
    
    handleFileSelect(event) {
      const files = Array.from(event.target.files)
      this.addFiles(files)
    },
    
    handleDragOver(event) {
      this.isDragOver = true
    },
    
    handleDragLeave(event) {
      this.isDragOver = false
    },
    
    handleDrop(event) {
      this.isDragOver = false
      const files = Array.from(event.dataTransfer.files)
      this.addFiles(files)
    },
    
    addFiles(files) {
      const validFiles = files.filter(file => this.validateFile(file))
      this.selectedFiles.push(...validFiles)
    },
    
    validateFile(file) {
      const maxSize = 100 * 1024 * 1024 // 100MB
      const allowedTypes = [
        'application/pdf',
        'application/msword',
        'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
        'application/vnd.ms-excel',
        'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
        'application/vnd.ms-powerpoint',
        'application/vnd.openxmlformats-officedocument.presentationml.presentation',
        'text/plain',
        'text/csv',
        'application/json',
        'image/jpeg',
        'image/png'
      ]
      
      if (file.size > maxSize) {
        alert(`File ${file.name} is too large. Maximum size is 100MB.`)
        return false
      }
      
      if (!allowedTypes.includes(file.type)) {
        alert(`File ${file.name} has an unsupported format.`)
        return false
      }
      
      return true
    },
    
    removeFile(index) {
      this.selectedFiles.splice(index, 1)
    },
    
    // External Integrations
    async checkIntegrationStatus() {
      try {
        // Check Jira status
        const jiraResponse = await axios.get(this.apiEndpoints.jira + 'status')
        this.jiraStatus = jiraResponse.data.connected ? 'connected' : 'disconnected'
        
        // Check Log 360 status
        const log360Response = await axios.get(this.apiEndpoints.log360 + 'status')
        this.log360Status = log360Response.data.connected ? 'connected' : 'disconnected'
        
        // Check Teams status
        const teamsResponse = await axios.get(this.apiEndpoints.teams + 'status')
        this.teamsStatus = teamsResponse.data.connected ? 'connected' : 'disconnected'
      } catch (error) {
        console.error('Error checking integration status:', error)
      }
    },
    
    openJiraIntegration() {
      // Open Jira integration modal or page
      this.$emit('open-integration', 'jira')
    },
    
    openLog360Integration() {
      // Open Log 360 integration modal or page
      this.$emit('open-integration', 'log360')
    },
    
    openTeamsIntegration() {
      // Open Teams integration modal or page
      this.$emit('open-integration', 'teams')
    },
    
    // AI Processing
    async startProcessing() {
      if (!this.canStartProcessing) return
      
      this.isUploading = true
      this.uploadProgress = 0
      this.uploadStatus = 'Preparing files for AI processing...'
      
      try {
        // Upload files
        const uploadPromises = this.selectedFiles.map(file => this.uploadFile(file))
        const uploadResults = await Promise.all(uploadPromises)
        
        // Start AI processing
        this.uploadStatus = 'Starting AI processing...'
        const processingPromises = uploadResults.map(result => this.processDocument(result))
        const processingResults = await Promise.all(processingPromises)
        
        this.processingResults = processingResults
        this.uploadStatus = 'AI processing completed!'
        this.uploadProgress = 100
        
      } catch (error) {
        console.error('Error during processing:', error)
        this.uploadStatus = 'Error during processing'
      } finally {
        this.isUploading = false
      }
    },
    
    async uploadFile(file) {
      const formData = new FormData()
      formData.append('file', file)
      formData.append('framework_id', this.selectedFramework?.id || '')
      formData.append('policy_id', this.selectedPolicyId || '')
      formData.append('subpolicy_id', this.selectedSubPolicyId || '')
      
      // Get JWT token for authentication
      const token = localStorage.getItem('access_token')
      const headers = { 'Content-Type': 'multipart/form-data' }
      if (token) {
        headers['Authorization'] = `Bearer ${token}`
      }
      
      const response = await axios.post(this.apiEndpoints.upload, formData, {
        headers
      })
      
      return response.data
    },
    
    async processDocument(uploadResult) {
      // Get JWT token for authentication
      const token = localStorage.getItem('access_token')
      const headers = { 'Content-Type': 'application/json' }
      if (token) {
        headers['Authorization'] = `Bearer ${token}`
      }
      
      const response = await axios.post(this.apiEndpoints.process, {
        document_id: uploadResult.document_id,
        processing_options: this.processingOptions
      }, {
        headers
      })
      
      return response.data
    },
    
    // Utility Methods
    getFrameworkIcon(category) {
      const icons = {
        'Information Security Management System': 'fas fa-shield-alt',
        'Cybersecurity Framework': 'fas fa-lock',
        'Controlled Unclassified Information': 'fas fa-file-shield',
        'Security Controls': 'fas fa-cogs'
      }
      return icons[category] || 'fas fa-folder'
    },
    
    getFileIcon(type) {
      const icons = {
        'application/pdf': 'fas fa-file-pdf',
        'application/msword': 'fas fa-file-word',
        'application/vnd.openxmlformats-officedocument.wordprocessingml.document': 'fas fa-file-word',
        'application/vnd.ms-excel': 'fas fa-file-excel',
        'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet': 'fas fa-file-excel',
        'application/vnd.ms-powerpoint': 'fas fa-file-powerpoint',
        'application/vnd.openxmlformats-officedocument.presentationml.presentation': 'fas fa-file-powerpoint',
        'text/plain': 'fas fa-file-alt',
        'text/csv': 'fas fa-file-csv',
        'application/json': 'fas fa-file-code',
        'image/jpeg': 'fas fa-file-image',
        'image/png': 'fas fa-file-image'
      }
      return icons[type] || 'fas fa-file'
    },
    
    getTaskIcon(status) {
      const icons = {
        'pending': 'fas fa-clock',
        'processing': 'fas fa-spinner fa-spin',
        'completed': 'fas fa-check',
        'failed': 'fas fa-times'
      }
      return icons[status] || 'fas fa-question'
    },
    
    getScoreClass(score) {
      if (score >= 80) return 'score-high'
      if (score >= 60) return 'score-medium'
      return 'score-low'
    },
    
    formatFileSize(bytes) {
      if (bytes === 0) return '0 Bytes'
      const k = 1024
      const sizes = ['Bytes', 'KB', 'MB', 'GB']
      const i = Math.floor(Math.log(bytes) / Math.log(k))
      return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i]
    },
    
    // Actions
    viewDetails(result) {
      this.$emit('view-details', result)
    },
    
    downloadReport(result) {
      this.$emit('download-report', result)
    },
    
    clearAll() {
      this.selectedFiles = []
      this.processingResults = []
      this.selectedFramework = null
      this.selectedPolicyId = ''
      this.selectedSubPolicyId = ''
      this.policies = []
      this.subpolicies = []
    },
    
    saveDraft() {
      // Save current state as draft
      const draft = {
        selectedFramework: this.selectedFramework,
        selectedPolicyId: this.selectedPolicyId,
        selectedSubPolicyId: this.selectedSubPolicyId,
        selectedFiles: this.selectedFiles.map(f => ({ name: f.name, size: f.size, type: f.type })),
        processingOptions: this.processingOptions
      }
      localStorage.setItem('ai_audit_draft', JSON.stringify(draft))
      alert('Draft saved successfully!')
    }
  }
}
</script>

<style scoped>
.enhanced-ai-audit-upload {
  max-width: 1200px;
  margin: 0 auto;
  padding: 20px;
}

.upload-header {
  text-align: center;
  margin-bottom: 30px;
}

.upload-header h2 {
  color: #2c3e50;
  margin-bottom: 10px;
}

.framework-selection {
  margin-bottom: 30px;
}

.framework-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 20px;
  margin-top: 20px;
}

.framework-card {
  border: 2px solid #e0e0e0;
  border-radius: 10px;
  padding: 20px;
  text-align: center;
  cursor: pointer;
  transition: all 0.3s ease;
}

.framework-card:hover {
  border-color: #3498db;
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(52, 152, 219, 0.2);
}

.framework-card.selected {
  border-color: #3498db;
  background-color: #f8f9fa;
}

.framework-icon {
  font-size: 2rem;
  color: #3498db;
  margin-bottom: 10px;
}

.framework-stats {
  display: flex;
  justify-content: space-around;
  margin-top: 10px;
  font-size: 0.9rem;
  color: #666;
}

.policy-selection {
  margin-bottom: 30px;
}

.selection-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 20px;
  margin-top: 20px;
}

.dropdown-group label {
  display: block;
  margin-bottom: 5px;
  font-weight: 500;
}

.form-control {
  width: 100%;
  padding: 10px;
  border: 1px solid #ddd;
  border-radius: 5px;
  font-size: 1rem;
}

.document-upload {
  margin-bottom: 30px;
}

.upload-area {
  border: 2px dashed #ddd;
  border-radius: 10px;
  padding: 40px;
  text-align: center;
  cursor: pointer;
  transition: all 0.3s ease;
  margin-top: 20px;
}

.upload-area:hover,
.upload-area.dragover {
  border-color: #3498db;
  background-color: #f8f9fa;
}

.upload-area.uploading {
  border-color: #f39c12;
  background-color: #fef9e7;
}

.upload-icon {
  font-size: 3rem;
  color: #3498db;
  margin-bottom: 20px;
}

.file-limit {
  color: #666;
  font-size: 0.9rem;
}

.selected-files {
  margin-top: 20px;
}

.file-list {
  display: flex;
  flex-direction: column;
  gap: 10px;
  margin-top: 10px;
}

.file-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 10px;
  border: 1px solid #ddd;
  border-radius: 5px;
  background-color: #f8f9fa;
}

.file-info {
  display: flex;
  align-items: center;
  gap: 10px;
}

.file-name {
  font-weight: 500;
}

.file-size {
  color: #666;
  font-size: 0.9rem;
}

.btn-remove {
  background: none;
  border: none;
  color: #e74c3c;
  cursor: pointer;
  padding: 5px;
}

.external-integrations {
  margin-bottom: 30px;
}

.integration-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 20px;
  margin-top: 20px;
}

.integration-card {
  border: 1px solid #ddd;
  border-radius: 10px;
  padding: 20px;
  text-align: center;
  cursor: pointer;
  transition: all 0.3s ease;
}

.integration-card:hover {
  border-color: #3498db;
  transform: translateY(-2px);
}

.integration-icon {
  font-size: 2rem;
  color: #3498db;
  margin-bottom: 10px;
}

.integration-status {
  margin-top: 10px;
  padding: 5px 10px;
  border-radius: 15px;
  font-size: 0.8rem;
  font-weight: 500;
}

.integration-status.connected {
  background-color: #d4edda;
  color: #155724;
}

.integration-status.disconnected {
  background-color: #f8d7da;
  color: #721c24;
}

.ai-processing-options {
  margin-bottom: 30px;
}

.options-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 20px;
  margin-top: 20px;
}

.option-card {
  border: 1px solid #ddd;
  border-radius: 10px;
  padding: 20px;
}

.option-card input[type="checkbox"] {
  margin-right: 10px;
}

.option-card label {
  display: flex;
  align-items: flex-start;
  gap: 10px;
  cursor: pointer;
}

.option-card label i {
  color: #3498db;
  margin-top: 2px;
}

.option-card label span {
  font-weight: 500;
}

.option-card label p {
  margin: 5px 0 0 0;
  color: #666;
  font-size: 0.9rem;
}

.upload-progress {
  margin-bottom: 30px;
  padding: 20px;
  border: 1px solid #ddd;
  border-radius: 10px;
  background-color: #f8f9fa;
}

.progress-bar {
  width: 100%;
  height: 20px;
  background-color: #e0e0e0;
  border-radius: 10px;
  overflow: hidden;
  margin: 10px 0;
}

.progress-fill {
  height: 100%;
  background-color: #3498db;
  transition: width 0.3s ease;
}

.processing-details {
  margin-top: 20px;
}

.task-item {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 5px 0;
}

.task-status {
  margin-left: auto;
  font-weight: 500;
}

.results-preview {
  margin-bottom: 30px;
}

.results-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 20px;
  margin-top: 20px;
}

.result-card {
  border: 1px solid #ddd;
  border-radius: 10px;
  padding: 20px;
  background-color: #f8f9fa;
}

.result-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 15px;
}

.result-status {
  padding: 5px 10px;
  border-radius: 15px;
  font-size: 0.8rem;
  font-weight: 500;
}

.result-status.completed {
  background-color: #d4edda;
  color: #155724;
}

.result-status.processing {
  background-color: #fff3cd;
  color: #856404;
}

.result-status.failed {
  background-color: #f8d7da;
  color: #721c24;
}

.result-content {
  margin-bottom: 15px;
}

.compliance-score,
.risk-level,
.mappings-count {
  display: flex;
  justify-content: space-between;
  margin-bottom: 5px;
}

.score-value {
  font-weight: 500;
}

.score-value.score-high {
  color: #27ae60;
}

.score-value.score-medium {
  color: #f39c12;
}

.score-value.score-low {
  color: #e74c3c;
}

.risk-value.high {
  color: #e74c3c;
}

.risk-value.medium {
  color: #f39c12;
}

.risk-value.low {
  color: #27ae60;
}

.result-actions {
  display: flex;
  gap: 10px;
}

.btn-view,
.btn-download {
  padding: 8px 16px;
  border: none;
  border-radius: 5px;
  cursor: pointer;
  font-size: 0.9rem;
}

.btn-view {
  background-color: #3498db;
  color: white;
}

.btn-download {
  background-color: #27ae60;
  color: white;
}

.action-buttons {
  display: flex;
  gap: 15px;
  justify-content: center;
  margin-top: 30px;
}

.btn-primary,
.btn-secondary,
.btn-outline {
  padding: 12px 24px;
  border: none;
  border-radius: 5px;
  cursor: pointer;
  font-size: 1rem;
  font-weight: 500;
  transition: all 0.3s ease;
}

.btn-primary {
  background-color: #3498db;
  color: white;
}

.btn-primary:hover:not(:disabled) {
  background-color: #2980b9;
}

.btn-primary:disabled {
  background-color: #bdc3c7;
  cursor: not-allowed;
}

.btn-secondary {
  background-color: #e74c3c;
  color: white;
}

.btn-secondary:hover {
  background-color: #c0392b;
}

.btn-outline {
  background-color: transparent;
  color: #3498db;
  border: 2px solid #3498db;
}

.btn-outline:hover {
  background-color: #3498db;
  color: white;
}
</style>
