<template>
  <div class="simple-test-page">
    <div class="audit-content">
      <h1 class="audit-title">Simple AI Audit Test</h1>
      
      <div class="audit-info-card">
        <h3>Debug Information</h3>
        <p><strong>Route Params:</strong> {{ $route.params }}</p>
        <p><strong>Audit ID from route:</strong> {{ $route.params.auditId }}</p>
        <p><strong>Current URL:</strong> {{ $route.fullPath }}</p>
        <p><strong>Component mounted:</strong> Yes</p>
      </div>
      
      <div class="upload-card">
        <h3>Test Upload Area</h3>
        <p>This is a simple test to verify the component is working.</p>
        <input type="file" multiple @change="handleFileSelect">
        <p>Selected files: {{ selectedFiles.length }}</p>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'SimpleAIAuditTest',
  data() {
    return {
      selectedFiles: []
    }
  },
  mounted() {
    console.log('🚀 SimpleAIAuditTest mounted')
    console.log('🚀 Route params:', this.$route.params)
    console.log('🚀 Audit ID:', this.$route.params.auditId)
  },
  methods: {
    handleFileSelect(event) {
      this.selectedFiles = Array.from(event.target.files)
      console.log('Files selected:', this.selectedFiles.length)
    }
  }
}
</script>

<style scoped>
@import './AssignAudit.css';

.simple-test-page {
  max-width: calc(100vw - 180px);
  max-height: 100vh;
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  justify-content: flex-start;
  box-sizing: border-box;
  margin-left: 280px;
  font-family: var(--font-family, inherit);
  color: var(--text-primary);
}

.audit-content {
  width: 100%;
  max-width: var(--form-container-max-width, 1400px);
  min-width: 0;
  display: flex;
  flex-direction: column;
  align-items: flex-start;
}

.audit-title {
  font-size: 2.2rem;
  font-weight: 700;
  color: var(--form-header-text, var(--card-view-title-color, var(--text-primary)));
  margin-bottom: 8px;
  margin-top: 8px;
  letter-spacing: 0.01em;
  position: relative;
  display: inline-block;
  padding-bottom: 6px;
  background: transparent;
  font-family: var(--font-family, inherit);
}

.audit-title::after {
  content: '';
  display: block;
  margin-top: 4px;
  margin-left: 0;
  height: 4px;
  width: 25%;
  background: var(--primary-color, #4f7cff);
  border-radius: 2px;
}

.audit-info-card, .upload-card {
  background: #f9fafe;
  border-radius: 10px;
  padding: 1.5rem;
  margin-bottom: 2rem;
  box-shadow: 0 2px 12px rgba(37,99,235,0.04);
  border-left: 4px solid #3498db;
  width: 100%;
}

.audit-info-card h3, .upload-card h3 {
  color: #2c3e50;
  margin-bottom: 15px;
}
</style>
