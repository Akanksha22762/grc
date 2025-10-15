<template>
  <div class="test-ai-audit">
    <h2>AI Audit Test Page</h2>
    <p>Audit ID: {{ $route.params.auditId }}</p>
    
    <div class="test-section">
      <h3>Test API Endpoints</h3>
      <button @click="testAuditDetails" class="btn btn-primary">Test Audit Details</button>
      <button @click="testDocuments" class="btn btn-secondary">Test Documents API</button>
      <button @click="testStatus" class="btn btn-success">Test Status API</button>
    </div>
    
    <div v-if="results" class="results">
      <h3>API Results:</h3>
      <pre>{{ JSON.stringify(results, null, 2) }}</pre>
    </div>
    
    <div v-if="error" class="error">
      <h3>Error:</h3>
      <p>{{ error }}</p>
    </div>
  </div>
</template>

<script>
import axios from 'axios'

export default {
  name: 'TestAIAudit',
  data() {
    return {
      results: null,
      error: null
    }
  },
  methods: {
    async testAuditDetails() {
      try {
        const response = await axios.get(`/api/audits/${this.$route.params.auditId}/task-details/`)
        this.results = response.data
        this.error = null
      } catch (err) {
        this.error = err.message
        this.results = null
      }
    },
    
    async testDocuments() {
      try {
        const response = await axios.get(`/api/ai-audit/${this.$route.params.auditId}/documents/`)
        this.results = response.data
        this.error = null
      } catch (err) {
        this.error = err.message
        this.results = null
      }
    },
    
    async testStatus() {
      try {
        const response = await axios.get(`/api/ai-audit/${this.$route.params.auditId}/status/`)
        this.results = response.data
        this.error = null
      } catch (err) {
        this.error = err.message
        this.results = null
      }
    }
  }
}
</script>

<style scoped>
.test-ai-audit {
  padding: 20px;
  max-width: 800px;
  margin: 0 auto;
}

.test-section {
  margin: 20px 0;
}

.btn {
  padding: 10px 20px;
  margin: 5px;
  border: none;
  border-radius: 4px;
  cursor: pointer;
}

.btn-primary {
  background: #007bff;
  color: white;
}

.btn-secondary {
  background: #6c757d;
  color: white;
}

.btn-success {
  background: #28a745;
  color: white;
}

.results, .error {
  margin-top: 20px;
  padding: 15px;
  border-radius: 4px;
}

.results {
  background: #f8f9fa;
  border: 1px solid #dee2e6;
}

.error {
  background: #f8d7da;
  border: 1px solid #f5c6cb;
  color: #721c24;
}

pre {
  white-space: pre-wrap;
  word-wrap: break-word;
}
</style>
