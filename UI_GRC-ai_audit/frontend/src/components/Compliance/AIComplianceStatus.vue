<template>
  <div class="ai-compliance-status">
    <div class="ai-status-header">
      <h3>
        <i class="fas fa-robot"></i>
        AI-Powered Compliance Status
      </h3>
      <div class="ai-confidence-badge" :class="getConfidenceClass(aiAnalysis.confidence_score)">
        {{ aiAnalysis.confidence_score }}% AI Confidence
      </div>
    </div>

    <div class="ai-analysis-card">
      <div class="compliance-status-display">
        <div class="status-main">
          <i :class="getStatusIcon(aiAnalysis.compliance_status)"></i>
          <span class="status-text">{{ aiAnalysis.compliance_status }}</span>
        </div>
        
        <div class="status-details">
          <div class="detail-item">
            <span class="label">Risk Level:</span>
            <span class="value" :class="getRiskClass(aiAnalysis.risk_level)">
              {{ aiAnalysis.risk_level }}
            </span>
          </div>
          
          <div class="detail-item">
            <span class="label">AI Model:</span>
            <span class="value">{{ aiAnalysis.ai_model_used }}</span>
          </div>
          
          <div class="detail-item">
            <span class="label">Analysis Time:</span>
            <span class="value">{{ formatTimestamp(aiAnalysis.analysis_timestamp) }}</span>
          </div>
        </div>
      </div>

      <div v-if="aiAnalysis.ai_recommendations && aiAnalysis.ai_recommendations.length > 0" class="ai-recommendations">
        <h4>
          <i class="fas fa-lightbulb"></i>
          AI Recommendations
        </h4>
        
        <div class="recommendations-list">
          <div 
            v-for="(rec, index) in aiAnalysis.ai_recommendations" 
            :key="index"
            class="recommendation-item"
            :class="getRecommendationClass(rec.priority)"
          >
            <div class="rec-header">
              <i :class="getRecommendationIcon(rec.type)"></i>
              <span class="rec-type">{{ rec.type.replace('_', ' ').toUpperCase() }}</span>
              <span class="rec-priority" :class="getPriorityClass(rec.priority)">
                {{ rec.priority.toUpperCase() }}
              </span>
            </div>
            
            <div class="rec-message">{{ rec.message }}</div>
            <div class="rec-action">
              <strong>Action:</strong> {{ rec.action }}
            </div>
          </div>
        </div>
      </div>

      <div class="ai-actions">
        <button 
          @click="refreshAnalysis" 
          class="btn-refresh"
          :disabled="loading"
        >
          <i class="fas fa-sync" :class="{ 'fa-spin': loading }"></i>
          Refresh AI Analysis
        </button>
        
        <button 
          @click="viewDetailedAnalysis" 
          class="btn-details"
        >
          <i class="fas fa-chart-line"></i>
          View Detailed Analysis
        </button>
      </div>
    </div>

    <!-- Loading State -->
    <div v-if="loading" class="ai-loading">
      <div class="loading-spinner">
        <i class="fas fa-robot fa-spin"></i>
      </div>
      <p>AI is analyzing compliance status...</p>
    </div>

    <!-- Error State -->
    <div v-if="error" class="ai-error">
      <i class="fas fa-exclamation-triangle"></i>
      <p>{{ error }}</p>
      <button @click="retryAnalysis" class="btn-retry">Retry Analysis</button>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import axios from 'axios'

const props = defineProps({
  complianceData: {
    type: Object,
    required: true
  },
  auditEvidence: {
    type: Object,
    default: () => ({})
  }
})

const emit = defineEmits(['status-updated', 'recommendation-clicked'])

// Reactive data
const aiAnalysis = ref({
  compliance_status: 'Not Compliant',
  confidence_score: 0,
  risk_level: 'High',
  ai_recommendations: [],
  analysis_timestamp: null,
  ai_model_used: 'fallback'
})

const loading = ref(false)
const error = ref(null)

// Computed properties
const isCompliant = computed(() => {
  return aiAnalysis.value.compliance_status === 'Fully Compliant'
})

const needsAttention = computed(() => {
  return aiAnalysis.value.risk_level === 'High' || 
         aiAnalysis.value.compliance_status === 'Not Compliant'
})

// Methods
const analyzeCompliance = async () => {
  try {
    loading.value = true
    error.value = null

    const response = await axios.post('/api/ai-compliance/analyze/', {
      compliance_data: props.complianceData,
      audit_evidence: props.auditEvidence
    })

    if (response.data.success) {
      aiAnalysis.value = response.data.ai_analysis
      emit('status-updated', aiAnalysis.value)
    } else {
      throw new Error(response.data.message || 'AI analysis failed')
    }
  } catch (err) {
    console.error('Error in AI compliance analysis:', err)
    error.value = err.message || 'Failed to analyze compliance with AI'
  } finally {
    loading.value = false
  }
}

const refreshAnalysis = () => {
  analyzeCompliance()
}

const retryAnalysis = () => {
  error.value = null
  analyzeCompliance()
}

const viewDetailedAnalysis = () => {
  // Emit event to parent component
  emit('recommendation-clicked', {
    type: 'detailed_analysis',
    data: aiAnalysis.value
  })
}

// Status display methods
const getStatusIcon = (status) => {
  const icons = {
    'Fully Compliant': 'fas fa-check-circle',
    'Partially Compliant': 'fas fa-exclamation-circle',
    'Not Compliant': 'fas fa-times-circle',
    'Not Applicable': 'fas fa-ban'
  }
  return icons[status] || 'fas fa-question-circle'
}

const getStatusClass = (status) => {
  const classes = {
    'Fully Compliant': 'status-compliant',
    'Partially Compliant': 'status-partial',
    'Not Compliant': 'status-non-compliant',
    'Not Applicable': 'status-not-applicable'
  }
  return classes[status] || 'status-unknown'
}

const getRiskClass = (risk) => {
  return `risk-${risk.toLowerCase()}`
}

const getConfidenceClass = (confidence) => {
  if (confidence >= 80) return 'confidence-high'
  if (confidence >= 60) return 'confidence-medium'
  return 'confidence-low'
}

const getRecommendationClass = (priority) => {
  return `rec-${priority.toLowerCase()}`
}

const getRecommendationIcon = (type) => {
  const icons = {
    'immediate_action': 'fas fa-exclamation-triangle',
    'risk_mitigation': 'fas fa-shield-alt',
    'improvement': 'fas fa-arrow-up',
    'monitoring': 'fas fa-eye',
    'system_error': 'fas fa-bug'
  }
  return icons[type] || 'fas fa-info-circle'
}

const getPriorityClass = (priority) => {
  return `priority-${priority.toLowerCase()}`
}

const formatTimestamp = (timestamp) => {
  if (!timestamp) return 'N/A'
  return new Date(timestamp).toLocaleString()
}

// Lifecycle
onMounted(() => {
  analyzeCompliance()
})
</script>

<style scoped>
.ai-compliance-status {
  background: #f8f9fa;
  border-radius: 8px;
  padding: 20px;
  margin: 20px 0;
  border: 1px solid #e9ecef;
}

.ai-status-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.ai-status-header h3 {
  margin: 0;
  color: #2c3e50;
  display: flex;
  align-items: center;
  gap: 10px;
}

.ai-confidence-badge {
  padding: 5px 12px;
  border-radius: 20px;
  font-size: 12px;
  font-weight: bold;
  text-transform: uppercase;
}

.confidence-high {
  background: #d4edda;
  color: #155724;
}

.confidence-medium {
  background: #fff3cd;
  color: #856404;
}

.confidence-low {
  background: #f8d7da;
  color: #721c24;
}

.ai-analysis-card {
  background: white;
  border-radius: 8px;
  padding: 20px;
  box-shadow: 0 2px 4px rgba(0,0,0,0.1);
}

.compliance-status-display {
  margin-bottom: 20px;
}

.status-main {
  display: flex;
  align-items: center;
  gap: 15px;
  margin-bottom: 15px;
  font-size: 18px;
  font-weight: bold;
}

.status-main i {
  font-size: 24px;
}

.status-compliant {
  color: #28a745;
}

.status-partial {
  color: #ffc107;
}

.status-non-compliant {
  color: #dc3545;
}

.status-not-applicable {
  color: #6c757d;
}

.status-details {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 15px;
}

.detail-item {
  display: flex;
  justify-content: space-between;
  padding: 8px 0;
  border-bottom: 1px solid #f0f0f0;
}

.detail-item .label {
  font-weight: 500;
  color: #6c757d;
}

.detail-item .value {
  font-weight: bold;
}

.risk-high {
  color: #dc3545;
}

.risk-medium {
  color: #ffc107;
}

.risk-low {
  color: #28a745;
}

.ai-recommendations {
  margin-top: 20px;
  padding-top: 20px;
  border-top: 1px solid #e9ecef;
}

.ai-recommendations h4 {
  margin: 0 0 15px 0;
  color: #2c3e50;
  display: flex;
  align-items: center;
  gap: 10px;
}

.recommendations-list {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.recommendation-item {
  padding: 15px;
  border-radius: 6px;
  border-left: 4px solid;
}

.rec-high {
  background: #f8d7da;
  border-left-color: #dc3545;
}

.rec-medium {
  background: #fff3cd;
  border-left-color: #ffc107;
}

.rec-low {
  background: #d4edda;
  border-left-color: #28a745;
}

.rec-header {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-bottom: 8px;
}

.rec-type {
  font-weight: bold;
  text-transform: uppercase;
  font-size: 12px;
}

.rec-priority {
  padding: 2px 8px;
  border-radius: 12px;
  font-size: 10px;
  font-weight: bold;
}

.priority-high {
  background: #dc3545;
  color: white;
}

.priority-medium {
  background: #ffc107;
  color: #212529;
}

.priority-low {
  background: #28a745;
  color: white;
}

.rec-message {
  margin-bottom: 5px;
  font-weight: 500;
}

.rec-action {
  font-size: 14px;
  color: #6c757d;
}

.ai-actions {
  display: flex;
  gap: 10px;
  margin-top: 20px;
}

.btn-refresh, .btn-details, .btn-retry {
  padding: 8px 16px;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 14px;
  display: flex;
  align-items: center;
  gap: 8px;
  transition: all 0.3s ease;
}

.btn-refresh {
  background: #007bff;
  color: white;
}

.btn-refresh:hover:not(:disabled) {
  background: #0056b3;
}

.btn-refresh:disabled {
  background: #6c757d;
  cursor: not-allowed;
}

.btn-details {
  background: #6c757d;
  color: white;
}

.btn-details:hover {
  background: #545b62;
}

.btn-retry {
  background: #dc3545;
  color: white;
}

.btn-retry:hover {
  background: #c82333;
}

.ai-loading, .ai-error {
  text-align: center;
  padding: 40px;
  color: #6c757d;
}

.loading-spinner {
  font-size: 48px;
  margin-bottom: 20px;
  color: #007bff;
}

.ai-error {
  color: #dc3545;
}

.ai-error i {
  font-size: 48px;
  margin-bottom: 20px;
}
</style>
