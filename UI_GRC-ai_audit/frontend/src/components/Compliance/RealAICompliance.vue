<template>
  <div class="real-ai-compliance">
    <div class="header">
      <h2>🤖 Advanced AI/ML Compliance Analysis</h2>
      <p>Real AI system using BERT transformers, neural networks, and machine learning models</p>
      <div class="ai-status">
        <span class="status-badge ai-powered">🧠 AI-Powered</span>
        <span class="status-badge ml-enabled">🤖 ML-Enabled</span>
        <span class="status-badge transformer">🔬 BERT Transformers</span>
      </div>
    </div>

    <!-- Compliance Selection -->
    <div class="selection-section">
      <h3>Select Compliance Items</h3>
      <div class="filters">
        <select v-model="selectedFramework" @change="loadComplianceItems">
          <option value="">All Frameworks</option>
          <option v-for="framework in frameworks" :key="framework.id" :value="framework.id">
            {{ framework.name }}
          </option>
        </select>
        
        <select v-model="selectedStatus" @change="loadComplianceItems">
          <option value="">All Statuses</option>
          <option value="Fully Compliant">Fully Compliant</option>
          <option value="Partially Compliant">Partially Compliant</option>
          <option value="Not Compliant">Not Compliant</option>
          <option value="Not Applicable">Not Applicable</option>
        </select>
      </div>

      <div class="compliance-list">
        <div v-if="loading" class="loading">
          <i class="fas fa-spinner fa-spin"></i> Loading compliance items...
        </div>
        
        <div v-else-if="complianceItems.length === 0" class="no-items">
          No compliance items found. Try adjusting your filters.
        </div>
        
        <div v-else class="items-grid">
          <div 
            v-for="item in complianceItems" 
            :key="item.id"
            class="compliance-item"
            :class="{ 'selected': selectedItems.includes(item.id) }"
            @click="toggleItem(item.id)"
          >
            <div class="item-header">
              <h4>{{ item.title || item.description }}</h4>
              <span class="status-badge" :class="getStatusClass(item.audit_findings_status)">
                {{ item.audit_findings_status || 'Unknown' }}
              </span>
            </div>
            <div class="item-details">
              <p><strong>Framework:</strong> {{ item.framework_name || 'Unknown' }}</p>
              <p><strong>Category:</strong> {{ item.category || 'General' }}</p>
              <p v-if="item.description" class="description">{{ item.description.substring(0, 100) }}...</p>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- AI Analysis Section -->
    <div v-if="selectedItems.length > 0" class="ai-analysis-section">
      <div class="analysis-header">
        <h3>AI Analysis ({{ selectedItems.length }} items selected)</h3>
        <button 
          @click="runAIAnalysis" 
          :disabled="aiLoading"
          class="btn-analyze"
        >
          <i class="fas fa-robot" :class="{ 'fa-spin': aiLoading }"></i>
          {{ aiLoading ? 'AI/ML Analyzing...' : 'Run AI/ML Analysis' }}
        </button>
        
        <button 
          @click="trainAIModels" 
          :disabled="training"
          class="btn-train"
        >
          <i class="fas fa-graduation-cap" :class="{ 'fa-spin': training }"></i>
          {{ training ? 'Training AI...' : 'Train AI Models' }}
        </button>
      </div>

      <div v-if="aiResults" class="ai-results">
        <div class="overview" v-if="aiResults.item_analyses && aiResults.item_analyses.length > 1">
          <div class="overview-card status-card">
            <div class="card-header">
              <i class="fas fa-shield-alt"></i>
              <h4>Overall Status</h4>
            </div>
            <div class="card-content">
              <div :class="getStatusClass(aiResults.overall_status)" class="status-badge-large">
                {{ aiResults.overall_status }}
              </div>
              <div class="status-description">
                AI-powered compliance assessment
              </div>
            </div>
          </div>
          
          <div class="overview-card confidence-card">
            <div class="card-header">
              <i class="fas fa-chart-line"></i>
              <h4>Confidence</h4>
            </div>
            <div class="card-content">
              <div class="confidence-score">
                {{ aiResults.overall_confidence }}%
              </div>
              <div class="confidence-bar">
                <div class="confidence-fill" :style="{width: aiResults.overall_confidence + '%'}"></div>
              </div>
            </div>
          </div>
          
          <div class="overview-card risk-card">
            <div class="card-header">
              <i class="fas fa-exclamation-triangle"></i>
              <h4>Risk Level</h4>
            </div>
            <div class="card-content">
              <div :class="getRiskClass(aiResults.overall_risk)" class="risk-badge-large">
                {{ aiResults.overall_risk }}
              </div>
              <div class="risk-description">
                AI-assessed risk level
              </div>
            </div>
          </div>
        </div>

        <div class="detailed-results">
          <div class="section-header">
            <h4><i class="fas fa-microscope"></i> Detailed Analysis</h4>
            <span class="item-count">{{ aiResults.item_analyses.length }} item(s) analyzed</span>
          </div>
          
          <div v-for="(result, index) in aiResults.item_analyses" :key="index" class="item-analysis-card">
            <div class="item-header">
              <h5>{{ result.title }}</h5>
              <div :class="getStatusClass(result.compliance_status)" class="status-indicator">
                {{ result.compliance_status }}
              </div>
            </div>
            
            <div class="item-metrics">
              <div class="metric-item">
                <div class="metric-label">
                  <i class="fas fa-chart-bar"></i>
                  Compliance Score
                </div>
                <div class="metric-value">
                  <span class="score-number">{{ result.compliance_score }}</span>
                  <span class="score-total">/100</span>
                </div>
                <div class="score-bar">
                  <div class="score-fill" :style="{width: result.compliance_score + '%'}"></div>
                </div>
              </div>
              
              <div class="metric-item">
                <div class="metric-label">
                  <i class="fas fa-layer-group"></i>
                  Framework
                </div>
                <div class="metric-value framework-badge">
                  {{ result.framework_detected }}
                </div>
              </div>
              
              <div class="metric-item">
                <div class="metric-label">
                  <i class="fas fa-bullseye"></i>
                  Confidence
                </div>
                <div class="metric-value">
                  {{ result.confidence_score?.toFixed(1) || 'N/A' }}%
                </div>
              </div>
            </div>
            
            <div v-if="result.ml_metrics" class="ml-metrics">
              <strong>AI/ML Metrics:</strong>
              <div class="metrics-grid">
                <div class="metric">
                  <span class="metric-label">Model Version:</span>
                  <span class="metric-value">{{ result.ml_metrics.model_version || 'Advanced AI/ML v2.0' }}</span>
                </div>
                <div class="metric">
                  <span class="metric-label">Confidence:</span>
                  <span class="metric-value">{{ result.confidence_score?.toFixed(1) || 'N/A' }}%</span>
                </div>
                <div class="metric">
                  <span class="metric-label">Features Analyzed:</span>
                  <span class="metric-value">{{ result.ml_metrics.feature_count || 'N/A' }}</span>
                </div>
              </div>
            </div>
            
            <div v-if="result.ai_recommendations" class="recommendations">
              <strong>AI Recommendations:</strong>
              <ul>
                <li v-for="rec in result.ai_recommendations" :key="rec">{{ rec }}</li>
              </ul>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'

const loading = ref(false)
const aiLoading = ref(false)
const frameworks = ref([])
const complianceItems = ref([])
const selectedItems = ref([])
const selectedFramework = ref('')
const selectedStatus = ref('')
const aiResults = ref(null)
const training = ref(false)

onMounted(() => {
  loadFrameworks()
  loadComplianceItems()
})

async function loadFrameworks() {
  try {
    const response = await axios.get('/api/ai-compliance/frameworks/')
    if (response.data.success) {
      frameworks.value = response.data.frameworks
    }
  } catch (error) {
    console.error('Error loading frameworks:', error)
  }
}

async function loadComplianceItems() {
  try {
    loading.value = true
    const response = await axios.get('/api/ai-compliance/data/')
    if (response.data.success) {
      let items = response.data.compliances
      
      // Filter by framework
      if (selectedFramework.value) {
        items = items.filter(item => item.framework_id === selectedFramework.value)
      }
      
      // Filter by status
      if (selectedStatus.value) {
        items = items.filter(item => item.audit_findings_status === selectedStatus.value)
      }
      
      complianceItems.value = items.slice(0, 20) // Limit to first 20 for performance
    }
  } catch (error) {
    console.error('Error loading compliance items:', error)
  } finally {
    loading.value = false
  }
}

function toggleItem(itemId) {
  const index = selectedItems.value.indexOf(itemId)
  if (index > -1) {
    selectedItems.value.splice(index, 1)
  } else {
    selectedItems.value.push(itemId)
  }
}

async function runAIAnalysis() {
  try {
    aiLoading.value = true
    const selectedItemsData = complianceItems.value.filter(item => 
      selectedItems.value.includes(item.id)
    )
    
    const analysisData = {
      compliance_items: selectedItemsData,
      analysis_type: 'batch_analysis'
    }
    
    // Get JWT token for authentication
    const token = localStorage.getItem('access_token')
    const headers = { 'Content-Type': 'application/json' }
    if (token) {
      headers['Authorization'] = `Bearer ${token}`
    }
    
    const response = await axios.post('/api/ai-compliance/analyze-batch/', analysisData, {
      headers
    })
    
    if (response.data.success) {
      aiResults.value = response.data.ai_analysis
    } else {
      throw new Error(response.data.message || 'AI analysis failed')
    }
  } catch (error) {
    console.error('Error in AI analysis:', error)
    alert('Error running AI analysis: ' + error.message)
  } finally {
    aiLoading.value = false
  }
}

async function trainAIModels() {
  try {
    training.value = true
    
    // Get JWT token for authentication
    const token = localStorage.getItem('access_token')
    const headers = { 'Content-Type': 'application/json' }
    if (token) {
      headers['Authorization'] = `Bearer ${token}`
    }
    
    const response = await axios.post('/api/ai-compliance/train/', {}, {
      headers
    })
    
    if (response.data.success) {
      alert(`✅ AI Models trained successfully!\n\nTraining Result: ${response.data.message}`)
      // Optionally reload compliance items to see updated analysis
      await loadComplianceItems()
    } else {
      throw new Error(response.data.message || 'AI training failed')
    }
  } catch (error) {
    console.error('Error training AI models:', error)
    alert('Error training AI models: ' + error.message)
  } finally {
    training.value = false
  }
}

function getStatusClass(status) {
  switch(status) {
    case 'Fully Compliant':
      return 'status-fully-compliant'
    case 'Partially Compliant':
      return 'status-partially-compliant'
    case 'Not Compliant':
      return 'status-non-compliant'
    case 'Critical Non-Compliant':
      return 'status-critical'
    default:
      return 'status-unknown'
  }
}

function getRiskClass(risk) {
  switch(risk) {
    case 'Low':
      return 'risk-low'
    case 'Medium':
      return 'risk-medium'
    case 'High':
      return 'risk-high'
    default:
      return 'risk-unknown'
  }
}
</script>

<style scoped>
.real-ai-compliance {
  max-width: 1200px;
  margin: 0 auto;
  padding: 20px;
}

.header {
  text-align: center;
  margin-bottom: 30px;
}

.header h2 {
  color: #2c3e50;
  margin-bottom: 10px;
}

.selection-section {
  background: #f8f9fa;
  padding: 20px;
  border-radius: 8px;
  margin-bottom: 30px;
}

.filters {
  display: flex;
  gap: 15px;
  margin-bottom: 20px;
}

.filters select {
  padding: 8px 12px;
  border: 1px solid #ddd;
  border-radius: 4px;
  background: white;
}

.compliance-list {
  min-height: 200px;
}

.loading, .no-items {
  text-align: center;
  padding: 40px;
  color: #666;
}

.items-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 15px;
}

.compliance-item {
  background: white;
  border: 2px solid #e9ecef;
  border-radius: 8px;
  padding: 15px;
  cursor: pointer;
  transition: all 0.3s ease;
}

.compliance-item:hover {
  border-color: #007bff;
  box-shadow: 0 2px 8px rgba(0,123,255,0.15);
}

.compliance-item.selected {
  border-color: #007bff;
  background: #f8f9ff;
}

.item-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 10px;
}

.item-header h4 {
  margin: 0;
  font-size: 14px;
  color: #2c3e50;
}

.status-badge {
  padding: 4px 8px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: bold;
}

.item-details p {
  margin: 5px 0;
  font-size: 12px;
  color: #666;
}

.description {
  font-style: italic;
}

.ai-analysis-section {
  background: white;
  border: 1px solid #e9ecef;
  border-radius: 8px;
  padding: 20px;
}

.analysis-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
  padding-bottom: 15px;
  border-bottom: 1px solid #e9ecef;
}

.btn-analyze {
  background: #007bff;
  color: white;
  border: none;
  padding: 10px 20px;
  border-radius: 6px;
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 8px;
}

.btn-analyze:hover:not(:disabled) {
  background: #0056b3;
}

.btn-analyze:disabled {
  background: #6c757d;
  cursor: not-allowed;
}

.btn-train {
  background: #28a745;
  color: white;
  border: none;
  padding: 10px 20px;
  border-radius: 6px;
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 8px;
  margin-left: 10px;
}

.btn-train:hover:not(:disabled) {
  background: #1e7e34;
}

.btn-train:disabled {
  background: #6c757d;
  cursor: not-allowed;
}

.ai-status {
  display: flex;
  gap: 10px;
  margin-top: 10px;
}

.status-badge {
  padding: 4px 8px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: bold;
}

.status-badge.ai-powered {
  background: #e3f2fd;
  color: #1976d2;
}

.status-badge.ml-enabled {
  background: #f3e5f5;
  color: #7b1fa2;
}

.status-badge.transformer {
  background: #e8f5e8;
  color: #388e3c;
}

.ml-metrics {
  margin-top: 15px;
  padding: 10px;
  background: #f0f8ff;
  border-radius: 6px;
  border-left: 4px solid #007bff;
}

.metrics-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 10px;
  margin-top: 8px;
}

.metric {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 5px 0;
}

.metric-label {
  font-size: 12px;
  color: #666;
  font-weight: bold;
}

.metric-value {
  font-size: 12px;
  color: #007bff;
  font-weight: bold;
}

.overview {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 20px;
  margin-bottom: 30px;
}

.overview-card {
  background: white;
  border-radius: 12px;
  padding: 20px;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
  border: 1px solid #e5e7eb;
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.overview-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 15px rgba(0, 0, 0, 0.15);
}

.card-header {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-bottom: 15px;
  color: #374151;
}

.card-header i {
  font-size: 18px;
  color: #6366f1;
}

.card-header h4 {
  margin: 0;
  font-size: 16px;
  font-weight: 600;
}

.card-content {
  text-align: center;
}

.status-badge-large {
  font-size: 18px;
  font-weight: bold;
  padding: 8px 16px;
  border-radius: 20px;
  margin-bottom: 8px;
  display: inline-block;
}

.status-fully-compliant {
  background: #d1fae5;
  color: #065f46;
}

.status-partially-compliant {
  background: #fef3c7;
  color: #92400e;
}

.status-non-compliant {
  background: #fee2e2;
  color: #991b1b;
}

.status-critical {
  background: #fecaca;
  color: #7f1d1d;
  font-weight: 900;
}

.confidence-score {
  font-size: 32px;
  font-weight: bold;
  color: #6366f1;
  margin-bottom: 10px;
}

.confidence-bar {
  width: 100%;
  height: 8px;
  background: #e5e7eb;
  border-radius: 4px;
  overflow: hidden;
}

.confidence-fill {
  height: 100%;
  background: linear-gradient(90deg, #ef4444, #f59e0b, #10b981);
  transition: width 0.3s ease;
}

.risk-badge-large {
  font-size: 16px;
  font-weight: bold;
  padding: 6px 12px;
  border-radius: 16px;
  margin-bottom: 8px;
  display: inline-block;
}

.risk-low {
  background: #d1fae5;
  color: #065f46;
}

.risk-medium {
  background: #fef3c7;
  color: #92400e;
}

.risk-high {
  background: #fee2e2;
  color: #991b1b;
}

.status-description,
.risk-description {
  font-size: 12px;
  color: #6b7280;
  font-style: italic;
}

.detailed-results {
  margin-top: 30px;
}

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
  padding-bottom: 10px;
  border-bottom: 2px solid #e5e7eb;
}

.section-header h4 {
  margin: 0;
  color: #374151;
  font-size: 18px;
  font-weight: 600;
}

.section-header h4 i {
  color: #6366f1;
  margin-right: 8px;
}

.item-count {
  background: #f3f4f6;
  color: #6b7280;
  padding: 4px 12px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 500;
}

.item-analysis-card {
  background: white;
  border-radius: 12px;
  padding: 24px;
  margin-bottom: 20px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
  border: 1px solid #e5e7eb;
  transition: box-shadow 0.2s ease;
}

.item-analysis-card:hover {
  box-shadow: 0 4px 8px rgba(0, 0, 0, 0.15);
}

.item-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
  padding-bottom: 15px;
  border-bottom: 1px solid #f3f4f6;
}

.item-header h5 {
  margin: 0;
  color: #1f2937;
  font-size: 16px;
  font-weight: 600;
  flex: 1;
}

.status-indicator {
  font-size: 14px;
  font-weight: bold;
  padding: 6px 12px;
  border-radius: 16px;
  white-space: nowrap;
}

.item-metrics {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 20px;
}

.metric-item {
  background: #f9fafb;
  padding: 16px;
  border-radius: 8px;
  border: 1px solid #e5e7eb;
}

.metric-label {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 12px;
  color: #6b7280;
  font-weight: 500;
  margin-bottom: 8px;
}

.metric-label i {
  color: #6366f1;
  font-size: 14px;
}

.metric-value {
  font-size: 20px;
  font-weight: bold;
  color: #1f2937;
  margin-bottom: 8px;
}

.score-number {
  font-size: 24px;
  color: #6366f1;
}

.score-total {
  font-size: 16px;
  color: #9ca3af;
}

.score-bar {
  width: 100%;
  height: 6px;
  background: #e5e7eb;
  border-radius: 3px;
  overflow: hidden;
}

.score-fill {
  height: 100%;
  background: linear-gradient(90deg, #ef4444, #f59e0b, #10b981);
  transition: width 0.3s ease;
}

.framework-badge {
  background: #6366f1;
  color: white;
  padding: 4px 8px;
  border-radius: 6px;
  font-size: 12px;
  display: inline-block;
}

.item-analysis {
  background: #f8f9fa;
  padding: 15px;
  border-radius: 6px;
  margin-bottom: 15px;
}

.item-analysis h5 {
  margin: 0 0 10px 0;
  color: #2c3e50;
}

.analysis-details {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 10px;
}

.detail-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 5px 0;
}

.detail-row .label {
  font-weight: bold;
  color: #666;
}

.recommendations {
  grid-column: 1 / -1;
  margin-top: 10px;
}

.recommendations ul {
  margin: 5px 0 0 20px;
  padding: 0;
}

.recommendations li {
  margin: 3px 0;
  font-size: 14px;
}

/* Status and Risk Colors */
.status-fully-compliant { color: #28a745; font-weight: bold; }
.status-partially-compliant { color: #ffc107; font-weight: bold; }
.status-non-compliant { color: #dc3545; font-weight: bold; }
.status-critical { color: #dc3545; font-weight: bold; text-transform: uppercase; }

.risk-low { color: #28a745; font-weight: bold; }
.risk-medium { color: #ffc107; font-weight: bold; }
.risk-high { color: #dc3545; font-weight: bold; }
</style>
