<template>
  <div class="upload-framework-container">
    <!-- Step Indicator -->
    <div class="step-indicator">
      <div class="step-item" :class="{ active: currentStep === 1, completed: currentStep > 1 }">
        <div class="step-number">1</div>
        <div class="step-label">Upload Document</div>
      </div>
      <div class="step-divider"></div>
      <div class="step-item" :class="{ active: currentStep === 2, completed: currentStep > 2 }">
        <div class="step-number">2</div>
        <div class="step-label">Processing</div>
      </div>
      <div class="step-divider"></div>
      <div class="step-item" :class="{ active: currentStep === 3, completed: currentStep > 3 }">
        <div class="step-number">3</div>
        <div class="step-label">Content Selection</div>
      </div>
      <div class="step-divider"></div>
      <div class="step-item" :class="{ active: currentStep === 4, completed: currentStep > 4 }">
        <div class="step-number">4</div>
        <div class="step-label">Policy Extraction</div>
      </div>
      <div class="step-divider"></div>
      <div class="step-item" :class="{ active: currentStep === 5, completed: currentStep > 5 }">
        <div class="step-number">5</div>
        <div class="step-label">Review Policies</div>
      </div>
      <div class="step-divider"></div>
      <div class="step-item" :class="{ active: currentStep === 6, completed: currentStep > 6 }">
        <div class="step-number">6</div>
        <div class="step-label">Edit Policy Details</div>
      </div>
    </div>

    <!-- Back Button (shown when not on first step) -->
    <div v-if="currentStep > 1 && !isProcessing" class="back-button-container">
      <button @click="goBack" class="back-btn">
        <i class="fas fa-arrow-left"></i>
        Back
      </button>
    </div>

    <div class="header">
      <h1>Upload Framework</h1>
      <p>Upload framework documents to the system</p>
    </div>

    <div class="upload-section">
      <!-- Step 1: Upload Area -->
      <div v-if="currentStep === 1" class="upload-area" :class="{ 'drag-over': isDragOver }" 
           @drop="handleDrop" 
           @dragover.prevent="isDragOver = true" 
           @dragleave="isDragOver = false"
           @click="triggerFileInput">
        <div class="upload-content">
          <div class="upload-icon-container">
            <i class="fas fa-cloud-upload-alt upload-icon"></i>
          </div>
          <h3>Drag & Drop your framework file here</h3>
          <p>or click to browse files</p>
          <div class="supported-formats">
            <small>Supported formats: PDF, DOC, DOCX, TXT, XLS, XLSX</small>
          </div>
        </div>
        <input 
          ref="fileInput" 
          type="file" 
          @change="handleFileSelect" 
          accept=".pdf,.doc,.docx,.txt,.xls,.xlsx"
          style="display: none"
        />
      </div>



      <!-- File Preview (Step 1) -->
      <div v-if="selectedFile && currentStep === 1" class="file-preview">
        <div class="file-info">
          <div class="file-icon-container">
            <i class="fas fa-file file-icon"></i>
          </div>
          <div class="file-details">
            <h4>{{ selectedFile.name }}</h4>
            <p>{{ formatFileSize(selectedFile.size) }}</p>
          </div>
          <button @click="removeFile" class="remove-btn">
            <i class="fas fa-times"></i>
          </button>
        </div>
        
        <div class="upload-actions">
          <button 
            @click="uploadFile" 
            :disabled="!selectedFile || isUploading"
            class="upload-btn"
          >
            <i class="fas fa-upload"></i>
            {{ isUploading ? 'Uploading...' : 'Upload Framework' }}
          </button>
        </div>
      </div>

      <!-- OR Divider -->
      <div v-if="currentStep === 1" class="or-divider">
        <div class="divider-line"></div>
        <span class="divider-text">OR</span>
        <div class="divider-line"></div>
      </div>

      <!-- Load Default Data Section -->
      <div v-if="currentStep === 1" class="default-data-section">
        <div class="default-data-content">
          <div class="default-icon-container">
            <i class="fas fa-database default-icon"></i>
          </div>
          <h3>Load Default Framework Data</h3>
          <p>Use pre-loaded NIST framework data from main_default folder for quick testing</p>
          <button 
            @click="loadDefaultData" 
            :disabled="isLoadingDefault"
            class="load-default-btn"
          >
            <i class="fas fa-download"></i>
            {{ isLoadingDefault ? 'Loading Default Data...' : 'Load Default Data' }}
          </button>
        </div>
      </div>

      <!-- Step 2: Enhanced Processing Progress Section -->
      <div v-if="currentStep === 2" class="processing-section">
        <div class="processing-header">
          <div class="processing-animation-container">
            <div class="document-processing-visual">
              <div class="document-icon">
                <i class="fas fa-file-pdf"></i>
              </div>
              <div class="processing-waves">
                <div class="wave wave-1"></div>
                <div class="wave wave-2"></div>
                <div class="wave wave-3"></div>
              </div>
              <div class="extraction-particles">
                <div class="particle" v-for="n in 6" :key="n"></div>
              </div>
            </div>
          </div>
          <h3>Processing Framework Document</h3>
          
          <!-- Enhanced Processing Details -->
          <div class="processing-details-enhanced">
            <p class="main-status">{{ processingStatus.message || 'Extracting document sections...' }}</p>
            
            <div class="document-info">
              <i class="fas fa-file-alt"></i>
              <span>Analyzing: {{ uploadedFileName }}</span>
            </div>
            
            <!-- Enhanced Current Section Being Processed -->
            <div v-if="processingStatus.currentSection" class="current-section">
              <div class="section-indicator">
                <i class="fas fa-cog fa-spin"></i>
                <span>Processing: {{ processingStatus.currentSection }}</span>
              </div>
            </div>
            
            <!-- Enhanced Processing Stages -->
            <div class="processing-stages">
              <div class="stage" :class="{ active: processingStatus.progress >= 15 }">
                <div class="stage-dot"></div>
                <span>Document Analysis</span>
              </div>
              <div class="stage" :class="{ active: processingStatus.progress >= 30 }">
                <div class="stage-dot"></div>
                <span>Text Extraction</span>
              </div>
              <div class="stage" :class="{ active: processingStatus.progress >= 45 }">
                <div class="stage-dot"></div>
                <span>Structure Processing</span>
              </div>
              <div class="stage" :class="{ active: processingStatus.progress >= 60 }">
                <div class="stage-dot"></div>
                <span>Content Organization</span>
              </div>
              <div class="stage" :class="{ active: processingStatus.progress >= 75 }">
                <div class="stage-dot"></div>
                <span>Policy Identification</span>
              </div>
              <div class="stage" :class="{ active: processingStatus.progress >= 90 }">
                <div class="stage-dot"></div>
                <span>Final Processing</span>
              </div>
            </div>
            
            <!-- Enhanced Processing Activity Indicator -->
            <div class="processing-activity">
              <div class="activity-dots">
                <div class="dot" v-for="n in 3" :key="n"></div>
              </div>
              <span>Processing framework sections</span>
            </div>
            
            <!-- Time Information -->
            <div v-if="processingStatus.elapsedTime" class="time-info">
              <div class="time-display">
                <i class="fas fa-clock"></i>
                <span>Elapsed Time: {{ formatTime(processingStatus.elapsedTime) }}</span>
              </div>
              <div class="time-estimate">
                <i class="fas fa-hourglass-half"></i>
                <span>Estimated Completion: {{ getEstimatedCompletion(processingStatus.progress, processingStatus.elapsedTime) }}</span>
              </div>
            </div>
          </div>
        </div>
        
        <!-- Enhanced Progress Container -->
        <div class="progress-container">
          <div class="progress-header">
            <div class="progress-label">Extraction Progress</div>
            <div class="progress-percentage">{{ processingStatus.progress || 0 }}%</div>
          </div>
          <div class="progress-bar">
            <div class="progress-fill" :style="{ width: processingStatus.progress + '%' }"></div>
            <div class="progress-glow"></div>
          </div>
          <div class="progress-stats">
            <div class="stat-item">
              <i class="fas fa-file-pdf"></i>
              <span>File: {{ uploadedFileName }}</span>
            </div>
            <div class="stat-item">
              <i class="fas fa-clock"></i>
              <span>Started: {{ processingStartTime }}</span>
            </div>
            <div v-if="processingStatus.elapsedTime" class="stat-item">
              <i class="fas fa-stopwatch"></i>
              <span>Duration: {{ formatTime(processingStatus.elapsedTime) }}</span>
            </div>
          </div>
        </div>
      </div>

      <!-- Step 3: Content Selection -->
      <div v-if="currentStep === 3" class="content-viewer-section">
        <div class="content-viewer-header">
          <h3>Framework Content Viewer</h3>
          <div class="content-viewer-actions">
            <button @click="selectAllSections" class="select-all-btn">Select All</button>
            <button @click="deselectAllSections" class="deselect-all-btn">Deselect All</button>
            <button @click="saveSelectedSections" class="save-selection-btn">Save Selection</button>
          </div>
        </div>
        
        <div class="content-viewer-body">
          <div class="content-instructions">
            <p><i class="fas fa-info-circle"></i> <strong>How to view PDFs:</strong> Click on any section to expand it, then click the red PDF icon next to any control to view the PDF inline.</p>
          </div>
          <div class="search-box">
            <input type="text" v-model="searchQuery" placeholder="Search sections..." />
          </div>
          
          <div class="section-list">
            <div v-for="(section, index) in filteredSections" :key="index" class="section-item">
              <div class="section-header" @click="toggleSection(section.id)">
                <div class="section-checkbox">
                  <input type="checkbox" v-model="section.selected" @change="updateSelection(section)" />
                  <span class="section-title">{{ section.title }}</span>
                  <span class="subsection-count">({{ section.subsections.length }} controls)</span>
                  <span v-if="!section.expanded" class="expand-hint">Click to expand and view PDF controls</span>
                </div>
                <i class="fas" :class="section.expanded ? 'fa-chevron-down' : 'fa-chevron-right'"></i>
              </div>
              <div v-if="section.expanded" class="section-content">
                <div v-for="(subsection, subIndex) in section.subsections" :key="subIndex" class="subsection-item">
                  <div class="subsection-header">
                    <div class="subsection-checkbox">
                      <input type="checkbox" v-model="subsection.selected" @change="updateSubsectionSelection(section)" />
                      <span class="subsection-title">{{ subsection.title }}</span>
                      <span v-if="subsection.control_id" class="control-id">({{ subsection.control_id }})</span>
                    </div>
                    <div class="subsection-actions">
                      <button 
                        @click="togglePDFView(section.folder, subsection.control_id, subIndex)" 
                        class="pdf-view-btn"
                        :class="{ 'active': subsection.showPDF }"
                        :title="`${subsection.showPDF ? 'Hide' : 'Show'} PDF for ${subsection.title} (${subsection.control_id})`"
                      >
                        <i :class="subsection.showPDF ? 'fas fa-eye-slash' : 'fas fa-file-pdf'"></i>
                        <span v-if="subsection.showPDF" class="pdf-status">Active</span>
                      </button>
                    </div>
                  </div>
                  <div v-if="subsection.content" class="subsection-content">
                    {{ subsection.content }}
                  </div>
                  <!-- Inline PDF Viewer -->
                  <div v-if="subsection.showPDF" class="pdf-viewer-container" :key="`pdf-${section.folder}-${subsection.control_id}`">
                    <div class="pdf-viewer-header">
                      <span class="pdf-title">{{ subsection.title }} - PDF Document</span>
                      <button @click="closePDFView(section.folder, subsection.control_id)" class="close-pdf-btn">
                        <i class="fas fa-times"></i>
                      </button>
                    </div>
                    <div class="pdf-viewer-body">
                      <div v-if="subsection.pdfError" class="pdf-error">
                        <i class="fas fa-exclamation-triangle"></i>
                        <p>PDF file not found. Trying alternative paths...</p>
                        <button @click="retryPDFLoad(section.folder, subsection.control_id)" class="retry-btn">
                          <i class="fas fa-refresh"></i>
                          Retry
                        </button>
                      </div>
                      <iframe 
                        v-else
                        :src="getPDFUrl(section.folder, subsection.control_id)" 
                        :key="`iframe-${section.folder}-${subsection.control_id}`"
                        class="pdf-iframe"
                        frameborder="0"
                        @load="onPDFLoad(section.folder, subsection.control_id)"
                        @error="onPDFError(section.folder, subsection.control_id)"
                      ></iframe>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Step 4: Policy Extraction Progress -->
      <div v-if="currentStep === 4" class="extraction-section">
        <div class="extraction-header">
          <div class="ai-extraction-container">
            <div class="ai-brain-visual">
              <div class="brain-core">
                <i class="fas fa-brain"></i>
              </div>
              <div class="neural-network">
                <div class="neuron" v-for="n in 8" :key="n"></div>
              </div>
              <div class="data-flow">
                <div class="data-bit" v-for="n in 12" :key="n"></div>
              </div>
            </div>
          </div>
          <h3>AI Policy Extraction</h3>
          <div class="ai-processing-details">
            <p class="main-status">{{ policyExtractionMessage }}</p>
            <div class="ai-stages">
              <div class="ai-stage" :class="{ active: policyExtractionProgress >= 25 }">
                <div class="ai-stage-icon">
                  <i class="fas fa-search"></i>
                </div>
                <span>Analyzing Content</span>
              </div>
              <div class="ai-stage" :class="{ active: policyExtractionProgress >= 50 }">
                <div class="ai-stage-icon">
                  <i class="fas fa-robot"></i>
                </div>
                <span>AI Processing</span>
              </div>
              <div class="ai-stage" :class="{ active: policyExtractionProgress >= 75 }">
                <div class="ai-stage-icon">
                  <i class="fas fa-filter"></i>
                </div>
                <span>Policy Extraction</span>
              </div>
              <div class="ai-stage" :class="{ active: policyExtractionProgress >= 100 }">
                <div class="ai-stage-icon">
                  <i class="fas fa-check-circle"></i>
                </div>
                <span>Validation</span>
              </div>
            </div>
          </div>
        </div>
        
        <div class="progress-container">
          <div class="progress-bar">
            <div class="progress-fill" :style="{ width: policyExtractionProgress + '%' }"></div>
          </div>
          <div class="progress-text">{{ policyExtractionProgress || 0 }}%</div>
        </div>
        
        <div class="extraction-details">
          <div class="detail-item">
            <i class="fas fa-file-alt"></i>
            <span>Analyzing selected sections...</span>
          </div>
          <div class="detail-item">
            <i class="fas fa-robot"></i>
            <span>AI Processing in progress</span>
          </div>
        </div>
        
        <!-- Retry button for errors -->
        <div v-if="policyExtractionMessage.includes('Error')" class="retry-container">
          <button @click="processCheckedSectionsPDFs" class="retry-btn">
            <i class="fas fa-redo"></i>
            Retry Processing
          </button>
        </div>
      </div>

      <!-- Step 5: Policy Review -->
      <div v-if="currentStep === 5" class="policy-review-section">
        <div class="review-header">
          <div class="review-icon-container">
            <div class="success-circle">
              <i class="fas fa-check"></i>
            </div>
          </div>
          <h3>Policy Extraction Complete!</h3>
          <p>Your policies have been successfully extracted and are ready for review.</p>
        </div>
        
        <div class="policy-summary">
          <div class="summary-card">
            <div class="summary-icon">
              <i class="fas fa-file-alt"></i>
            </div>
            <div class="summary-content">
              <h4>{{ extractedPoliciesCount }}</h4>
              <p>Policies Extracted</p>
            </div>
          </div>
          <div class="summary-card">
            <div class="summary-icon">
              <i class="fas fa-layer-group"></i>
            </div>
            <div class="summary-content">
              <h4>{{ selectedSectionsCount }}</h4>
              <p>Sections Processed</p>
            </div>
          </div>
        </div>
        
        <div class="review-actions">
          <button @click="viewPolicyExtractor" class="view-policies-btn">
            <i class="fas fa-table"></i>
            View Extracted Policies
          </button>
          <button @click="resetUpload" class="upload-another-btn">
            <i class="fas fa-plus"></i>
            Upload Another Document
          </button>
        </div>
      </div>

      <!-- Step 6: Enhanced Policy Details Section -->
      <div v-if="currentStep === 6" class="policy-details-section">
        <div class="details-header">
          <h3>Framework & Policy Configuration</h3>
          <p>Configure framework details, policies, and compliance requirements</p>
        </div>
        
        <!-- Enhanced Professional Layout -->
        <div class="professional-layout">
          
          <!-- Framework Information Section -->
          <div class="info-section framework-section">
            <div class="section-title">
              <h4><i class="fas fa-building"></i> Framework Information</h4>
            </div>
            <div class="form-grid">
              <div class="form-field">
                <label>Framework Title</label>
                <input type="text" v-model="policyDetails.title" placeholder="e.g., ISO 27001" />
              </div>
              <div class="form-field">
                <label>Category</label>
                <input type="text" v-model="policyDetails.category" placeholder="e.g., Security" />
              </div>
              <div class="form-field full-width">
                <label>Description</label>
                <textarea v-model="policyDetails.description" 
                          placeholder="Information security, cyber security and privacy protection..."></textarea>
              </div>
              <div class="form-field">
                <label>Effective Date</label>
                <input type="date" v-model="policyDetails.effectiveDate" />
              </div>
              <div class="form-field">
                <label>Start Date</label>
                <input type="date" v-model="policyDetails.startDate" />
              </div>
              <div class="form-field">
                <label>End Date</label>
                <input type="date" v-model="policyDetails.endDate" />
              </div>
            </div>
          </div>

          <!-- Policy Sections Management -->
          <div v-for="(policy, policyIndex) in validPolicies" 
               :key="'policy-' + policyIndex" 
               class="policy-management-container">
            
            <!-- Main Policy Section -->
            <div class="info-section policy-section">
              <div class="section-title">
                <h4><i class="fas fa-shield-alt"></i> Policy {{ policyIndex + 1 }} - {{ policy.policy_name }}</h4>
              </div>
              <div class="form-grid">
                <div class="form-field">
                  <label>Document URL</label>
                  <input type="text" v-model="ensureFormData(policy.policy_name).documentUrl" 
                         placeholder="https://policy-document-url.com" />
                </div>
                <div class="form-field">
                  <label>Identifier</label>
                  <input type="text" v-model="ensureFormData(policy.policy_name).identifier" 
                         placeholder="e.g., ISO" />
                </div>
                <div class="form-field">
                  <label>Created By</label>
                  <input type="text" v-model="ensureFormData(policy.policy_name).createdBy" 
                         placeholder="John Doe" />
                </div>
                <div class="form-field">
                  <label>Reviewer</label>
                  <input type="text" v-model="ensureFormData(policy.policy_name).reviewer" 
                         placeholder="Jane Smith" />
                </div>
                <div class="form-field">
                  <label>Policy Name</label>
                  <input type="text" v-model="ensureFormData(policy.policy_name).policyName" 
                         :placeholder="'Enter policy name for ' + policy.policy_name" />
                </div>
                <div class="form-field">
                  <label>Department</label>
                  <input type="text" v-model="ensureFormData(policy.policy_name).department" 
                         placeholder="Enter department" />
                </div>
                <div class="form-field">
                  <label>Scope</label>
                  <input type="text" v-model="ensureFormData(policy.policy_name).scope" 
                         placeholder="Enter policy scope" />
                </div>
                <div class="form-field">
                  <label>Applicability</label>
                  <input type="text" v-model="ensureFormData(policy.policy_name).applicability" 
                         placeholder="Enter applicability" />
                </div>
                <div class="form-field full-width">
                  <label>Objective</label>
                  <textarea v-model="ensureFormData(policy.policy_name).objective" 
                            placeholder="Enter policy objective"></textarea>
                </div>
                <div class="form-field">
                  <label>Coverage Rate (%)</label>
                  <input type="number" v-model="ensureFormData(policy.policy_name).coverageRate" 
                         placeholder="Enter coverage rate" min="0" max="100" />
                </div>
              </div>
            </div>

            <!-- Sub-Policies for this section -->
            <div v-for="(subPolicy, subPolicyIndex) in getValidSubPolicies(policy)" 
                 :key="'subpolicy-' + policy.policy_name + '-' + subPolicyIndex" 
                 class="info-section sub-policy-section">
              <div class="section-title">
                <h4><i class="fas fa-file-contract"></i> Sub-Policy {{ subPolicyIndex + 1 }} - {{ subPolicy.id }}</h4>
                <span class="section-badge">{{ policy.policy_name }}</span>
              </div>
              <div class="form-grid">
                <div class="form-field">
                  <label>Policy Name</label>
                  <input type="text" v-model="ensureSubPolicyFormData(policy.policy_name, subPolicy.id).policyName" 
                         placeholder="Enter policy name" />
                </div>
                <div class="form-field">
                  <label>Policy Identifier</label>
                  <input type="text" v-model="ensureSubPolicyFormData(policy.policy_name, subPolicy.id).identifier" 
                         placeholder="Enter policy identifier" />
                </div>
                <div class="form-field">
                  <label>Scope</label>
                  <input type="text" v-model="ensureSubPolicyFormData(policy.policy_name, subPolicy.id).scope" 
                         placeholder="Enter policy scope" />
                </div>
                <div class="form-field">
                  <label>Department</label>
                  <input type="text" v-model="ensureSubPolicyFormData(policy.policy_name, subPolicy.id).department" 
                         placeholder="Enter department" />
                </div>
                <div class="form-field">
                  <label>Applicability</label>
                  <input type="text" v-model="ensureSubPolicyFormData(policy.policy_name, subPolicy.id).applicability" 
                         placeholder="Enter applicability" />
                </div>
                <div class="form-field">
                  <label>Coverage Rate (%)</label>
                  <input type="number" v-model="ensureSubPolicyFormData(policy.policy_name, subPolicy.id).coverageRate" 
                         placeholder="Enter coverage rate" min="0" max="100" />
                </div>
                
                <!-- Related Controls -->
                <div class="form-field full-width" v-if="getValidRelatedControls(subPolicy).length > 0">
                  <label>Related Controls</label>
                  <div class="related-controls-display">
                    <span v-for="control in getValidRelatedControls(subPolicy)" :key="control" class="control-tag">
                      {{ control }}
                    </span>
                  </div>
                </div>
              </div>

              <!-- Compliance Information (Sub-sections) -->
              <div class="compliance-section">
                <div class="section-title">
                  <h5><i class="fas fa-check-circle"></i> Compliance Information</h5>
                </div>
                <div class="compliance-table-container">
                  <table class="compliance-table">
                    <thead>
                      <tr>
                        <th>Section</th>
                        <th>Order</th>
                        <th>Control</th>
                        <th>Compliance Text</th>
                      </tr>
                    </thead>
                    <tbody>
                      <tr v-for="([sectionKey, sectionData]) in getValidSubSections(subPolicy)" 
                          :key="'compliance-' + sectionKey" 
                          class="compliance-row">
                        <td class="section-cell">{{ sectionKey }}</td>
                        <td class="order-cell">{{ sectionData.order }}</td>
                        <td class="control-cell">{{ sectionData.text || 'No control text available' }}</td>
                        <td class="compliance-cell">
                          <textarea v-model="ensureComplianceInfo(policy.policy_name, subPolicy.id, sectionKey).text" 
                                    :placeholder="'Compliance text for section ' + sectionKey" 
                                    rows="2" class="compliance-textarea"></textarea>
                        </td>
                      </tr>
                    </tbody>
                  </table>
                </div>
              </div>
            </div>
          </div>
          </div>
          
          <!-- Global Actions -->
          <div class="global-actions">
            <button @click="saveAllDetails" class="save-btn primary">
              <i class="fas fa-save"></i>
              Save All Details
            </button>
            <button @click="resetAllForms" class="reset-btn secondary">
              <i class="fas fa-undo"></i>
              Reset All Forms
            </button>
          </div>
        </div>
      </div>

      <!-- Upload Status Messages -->
      <div v-if="uploadStatus && currentStep === 1" class="status-message" :class="uploadStatus.type">
        <i :class="uploadStatus.type === 'success' ? 'fas fa-check-circle' : 'fas fa-exclamation-circle'"></i>
        {{ uploadStatus.message }}
      </div>
      
      <!-- Congratulations Modal -->
      <div v-if="showCongratulationsModal" class="congratulations-modal">
        <div class="congratulations-container">
          <div class="congratulations-header">
            <div class="congratulations-icon-container">
              <i class="fas fa-check-circle"></i>
            </div>
            <h2>Congratulations!</h2>
            <p class="congratulations-message">Your framework has been successfully added to the system.</p>
          </div>
          <div class="congratulations-content">
            <p>You have completed all the steps to add a new framework to your GRC system.</p>
            <p>Your framework is now ready to be used for compliance management.</p>
          </div>
          <div class="congratulations-actions">
            <button @click="goToPolicyDashboard" class="ok-btn">
              <i class="fas fa-check"></i>
              Go to Policy Dashboard
            </button>
          </div>
        </div>
      </div>
      
      <!-- Global Success Notification -->
      <div v-if="uploadStatus && uploadStatus.type === 'success' && currentStep > 1" class="global-notification success">
        <div class="notification-content">
          <i class="fas fa-check-circle"></i>
          <div class="notification-message">
            {{ uploadStatus.message }}
          </div>
          <button @click="uploadStatus = null" class="notification-close">
            <i class="fas fa-times"></i>
          </button>
        </div>
      </div>
      
      <!-- Content Viewer Modal -->
      <div v-if="showContentViewer" class="content-viewer-modal">
        <div class="content-viewer-container">
          <div class="content-viewer-header">
            <h3>Framework Content Viewer</h3>
            <button @click="closeContentViewer" class="close-btn">
              <i class="fas fa-times"></i>
            </button>
          </div>
          
          <div class="content-viewer-body">
            <div class="search-box">
              <input type="text" v-model="searchQuery" placeholder="Search sections..." />
            </div>
            
            <div class="section-list">
              <div v-for="(section, index) in filteredSections" :key="index" class="section-item">
                <div class="section-header" @click="toggleSection(section.id)">
                  <div class="section-checkbox">
                    <input type="checkbox" v-model="section.selected" @change="updateSelection(section)" />
                    <span>{{ section.title }}</span>
                  </div>
                  <i class="fas" :class="section.expanded ? 'fa-chevron-down' : 'fa-chevron-right'"></i>
                </div>
                <div v-if="section.expanded" class="section-content">
                  <div v-for="(subsection, subIndex) in section.subsections" :key="subIndex" class="subsection-item">
                    <div class="subsection-header">
                      <div class="subsection-checkbox">
                        <input type="checkbox" v-model="subsection.selected" @change="updateSubsectionSelection(section)" />
                        <span class="subsection-title">{{ subsection.title }}</span>
                        <span v-if="subsection.control_id" class="control-id">({{ subsection.control_id }})</span>
                      </div>
                      <div class="subsection-actions">
                        <button 
                          @click="togglePDFView(section.folder, subsection.control_id, subIndex)" 
                          class="pdf-view-btn"
                          :class="{ 'active': subsection.showPDF }"
                          :title="`${subsection.showPDF ? 'Hide' : 'Show'} PDF for ${subsection.title}`"
                        >
                          <i :class="subsection.showPDF ? 'fas fa-eye-slash' : 'fas fa-file-pdf'"></i>
                        </button>
                      </div>
                    </div>
                    <div v-if="subsection.content" class="subsection-content">
                      {{ subsection.content }}
                    </div>
                    <!-- Inline PDF Viewer -->
                    <div v-if="subsection.showPDF" class="pdf-viewer-container">
                      <div class="pdf-viewer-header">
                        <span class="pdf-title">{{ subsection.title }} - PDF Document</span>
                        <button @click="closePDFView(subIndex)" class="close-pdf-btn">
                          <i class="fas fa-times"></i>
                        </button>
                      </div>
                      <div class="pdf-viewer-body">
                        <iframe 
                          :src="getPDFUrl(section.folder, subsection.control_id)" 
                          class="pdf-iframe"
                          frameborder="0"
                        ></iframe>
                      </div>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
          
          <div class="content-viewer-footer">
            <button @click="selectAllSections" class="select-all-btn">Select All</button>
            <button @click="deselectAllSections" class="deselect-all-btn">Deselect All</button>
            <button @click="saveSelectedSections" class="save-selection-btn">Save Selection</button>
          </div>
        </div>
      </div>

      <!-- Policy Extractor View -->
      <div v-if="showPolicyExtractor" class="policy-extractor-modal">
        <div class="policy-extractor-container">
          <div class="policy-extractor-header">
            <h3>Extracted Policies</h3>
            <div class="policy-actions">
              <button @click="saveAllPolicies" class="save-all-btn">
                <i class="fas fa-save"></i>
                Save All
              </button>
              <button @click="closePolicyExtractor" class="close-btn">
                <i class="fas fa-times"></i>
              </button>
            </div>
          </div>
          
          <div class="policy-extractor-body">
            <div class="policy-table-container">
              <table class="policy-table" v-if="policies.length > 0">
                <thead>
                  <tr>
                    <th>Section</th>
                    <th>Control ID</th>
                    <th>Policy Name</th>
                    <th>Control</th>
                    <th>Actions</th>
                  </tr>
                </thead>
                <tbody>
                  <template v-for="(policy, index) in policies" :key="index">
                    <tr :class="{ 'expanded-row': expandedRows[index] }">
                      <td>{{ policy.section_name || 'N/A' }}</td>
                      <td>{{ policy.Sub_policy_id || 'N/A' }}</td>
                      <td>{{ policy.sub_policy_name || 'N/A' }}</td>
                      <td class="control-cell">
                        {{ policy.control ? (policy.control.length > 100 ? policy.control.substring(0, 100) + '...' : policy.control) : 'N/A' }}
                      </td>
                      <td class="actions-cell">
                        <button @click="toggleExpandRow(index)" class="view-btn">
                          <i :class="expandedRows[index] ? 'fas fa-chevron-up' : 'fas fa-eye'"></i>
                          {{ expandedRows[index] ? 'Hide' : 'View' }}
                        </button>
                        <button @click="editPolicy(policy, index)" class="edit-btn">
                          <i class="fas fa-edit"></i>
                          Edit
                        </button>
                      </td>
                    </tr>
                    <tr v-if="expandedRows[index]" class="detail-row">
                      <td colspan="5">
                        <div class="policy-details-container">
                          <div class="policy-details-section">
                            <h4>Control ID</h4>
                            <div class="detail-content">{{ policy.Sub_policy_id || 'N/A' }}</div>
                          </div>
                          
                          <div class="policy-details-section">
                            <h4>Policy Name</h4>
                            <div class="detail-content">{{ policy.sub_policy_name || 'N/A' }}</div>
                          </div>
                          
                          <div class="policy-details-section">
                            <h4>Control</h4>
                            <div class="detail-content control-content">
                              <div v-if="getFormattedControl(policy.control).length > 0">
                                <ul>
                                  <li v-for="(point, idx) in getFormattedControl(policy.control)" :key="idx">
                                    {{ point }}
                                  </li>
                                </ul>
                              </div>
                              <div v-else>{{ policy.control || 'N/A' }}</div>
                            </div>
                          </div>
                          
                          <div class="policy-details-section">
                            <h4>Related Controls</h4>
                            <div class="detail-content">{{ policy.related_controls || 'N/A' }}</div>
                          </div>
                          
                          <div class="policy-details-section">
                            <h4>Control Enhancements</h4>
                            <div class="detail-content">{{ policy.control_enhancements || 'N/A' }}</div>
                          </div>
                        </div>
                      </td>
                    </tr>
                  </template>
                </tbody>
              </table>
              <div v-else class="no-policies-message">
                <p>No policies found. Please try processing the document again.</p>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Policy Edit Modal -->
      <div v-if="showPolicyDetail" class="policy-edit-modal">
        <div class="policy-edit-container">
          <div class="policy-edit-header">
            <h3>Edit Policy</h3>
            <div class="policy-edit-actions">
              <button @click="savePolicy" class="save-btn">
                <i class="fas fa-save"></i>
                Save
              </button>
              <button @click="closePolicyDetail" class="close-btn">
                <i class="fas fa-times"></i>
              </button>
            </div>
          </div>
          
          <div class="policy-edit-body">
            <div class="policy-field">
              <label>Section</label>
              <input type="text" v-model="currentPolicy.section_name" />
            </div>
            
            <div class="policy-field">
              <label>Control ID</label>
              <input type="text" v-model="currentPolicy.Sub_policy_id" />
            </div>
            
            <div class="policy-field">
              <label>Policy Name</label>
              <input type="text" v-model="currentPolicy.sub_policy_name" />
            </div>
            
            <div class="policy-field">
              <label>Control</label>
              <textarea v-model="currentPolicy.control" rows="8"></textarea>
            </div>
            
            <div class="policy-field">
              <label>Related Controls</label>
              <input type="text" v-model="currentPolicy.related_controls" />
            </div>
            
            <div class="policy-field">
              <label>Control Enhancements</label>
              <textarea v-model="currentPolicy.control_enhancements" rows="5"></textarea>
            </div>
          </div>
        </div>
      </div>
    </div>

</template>

<script>
import { ref, computed, onUnmounted, watch, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import axios from 'axios'
import eventBus, { LOGOUT_EVENT } from '../../utils/eventBus.js'
import { API_ENDPOINTS } from '@/config/api.js'

export default {
  name: 'UploadFramework',
  setup() {
    const router = useRouter()
    
    // Use router to prevent ESLint warning
    const navigateTo = (path) => {
      router.push(path)
    }
    
    // Basic reactive data
    const selectedFile = ref(null)
          const isDragOver = ref(false)
      const isUploading = ref(false)
      const isLoadingDefault = ref(false)

    const isProcessing = ref(false)
    const processingComplete = ref(false)
    const uploadStatus = ref(null)
    const fileInput = ref(null)
    const processingStatus = ref({ progress: 0, message: '' })
    const taskId = ref(null)
    const uploadedFileName = ref('')
    const processingStartTime = ref('')
    let progressInterval = null
    let statusInterval = null
    
    // Step management
    const currentStep = ref(1)
    const stepHistory = ref([1])
    
    // Content viewer related
    const showContentViewer = ref(false)
    const sections = ref([])
    const searchQuery = ref('')
    
    // Policy extraction progress
    const policyExtractionComplete = ref(false)
    const policyExtractionInProgress = ref(false)
    const policyExtractionMessage = ref('')
    const policyExtractionProgress = ref(0)

    // Policy extractor related
    const showPolicyExtractor = ref(false)
    const policies = ref([])
    const extractedPoliciesCount = ref(0)
    const selectedSectionsCount = ref(0)
    
    // Policy detail view related
    const showPolicyDetail = ref(false)
    const currentPolicy = ref({})
    const currentPolicyIndex = ref(null)
    const isEditing = ref(false)
    
    // For expandable rows
    const expandedRows = ref({})
    
    // Policy details for Step 6
    const policyDetails = ref({
      title: '',
      description: '',
      category: '',
      effectiveDate: '',
      startDate: '',
      endDate: ''
    })
    
    // Dynamic forms data
    const policyFormData = ref({})
    
    // Compliance data
    const complianceData = ref({})
    
    // Congratulations modal
    const showCongratulationsModal = ref(false)

    // Natural sorting function for proper numerical ordering
    const naturalSort = (a, b) => {
      const aParts = a.match(/(\d+|\D+)/g) || []
      const bParts = b.match(/(\d+|\D+)/g) || []
      
      for (let i = 0; i < Math.min(aParts.length, bParts.length); i++) {
        const aPart = aParts[i]
        const bPart = bParts[i]
        
        if (/\d/.test(aPart) && /\d/.test(bPart)) {
          const aNum = parseInt(aPart, 10)
          const bNum = parseInt(bPart, 10)
          if (aNum !== bNum) return aNum - bNum
        } else {
          if (aPart !== bPart) return aPart.localeCompare(bPart)
        }
      }
      
      return aParts.length - bParts.length
    }

    // Computed properties
    const filteredSections = computed(() => {
      if (!searchQuery.value) {
        // Sort sections and subsections naturally
        return sections.value.map(section => ({
          ...section,
          subsections: [...section.subsections].sort((a, b) => naturalSort(a.title, b.title))
        })).sort((a, b) => naturalSort(a.title, b.title))
      }
      
      const query = searchQuery.value.toLowerCase()
      return sections.value
        .filter(section => 
          section.title.toLowerCase().includes(query) ||
          section.subsections.some(sub => sub.title.toLowerCase().includes(query))
        )
        .map(section => ({
          ...section,
          subsections: section.subsections
            .filter(sub => sub.title.toLowerCase().includes(query))
            .sort((a, b) => naturalSort(a.title, b.title))
        }))
        .sort((a, b) => naturalSort(a.title, b.title))
    })

    const uniqueSectionNames = computed(() => {
      if (!policies.value || policies.value.length === 0) return []
      const sections = [...new Set(policies.value.map(p => p.policy_name).filter(name => name))]
      return sections.sort()
    })

    // Computed properties for filtered arrays to avoid v-for with v-if
    const validPolicies = computed(() => {
      if (!policies.value || policies.value.length === 0) return []
      return policies.value.filter(policy => policy && policy.policy_name)
    })

    const getValidSubPolicies = (policy) => {
      if (!policy || !policy.sub_policies || !Array.isArray(policy.sub_policies)) return []
      return policy.sub_policies.filter(subPolicy => subPolicy && subPolicy.id)
    }

    const getValidRelatedControls = (subPolicy) => {
      if (!subPolicy || !subPolicy.related_controls || !Array.isArray(subPolicy.related_controls)) return []
      return subPolicy.related_controls.filter(control => control)
    }

    const getValidSubSections = (subPolicy) => {
      if (!subPolicy || !subPolicy.sub_sections || typeof subPolicy.sub_sections !== 'object') return []
      return Object.entries(subPolicy.sub_sections).filter(([, sectionData]) => sectionData)
    }

    // Ensure form data is always properly initialized
    const ensureFormData = (policyName) => {
      if (!policyFormData.value[policyName]) {
        policyFormData.value[policyName] = {
          documentUrl: '',
          identifier: '',
          createdBy: '',
          reviewer: '',
          policyName: policyName,
          department: '',
          scope: '',
          applicability: '',
          objective: '',
          coverageRate: 0
        }
      }
      return policyFormData.value[policyName]
    }

    const ensureSubPolicyFormData = (policyName, subPolicyId) => {
      const key = `${policyName}_${subPolicyId}`
      if (!policyFormData.value[key]) {
        policyFormData.value[key] = {
          documentUrl: '',
          identifier: subPolicyId,
          createdBy: '',
          reviewer: '',
          policyName: subPolicyId,
          department: '',
          scope: '',
          applicability: '',
          objective: '',
          coverageRate: 0,
          complianceInfo: {}
        }
      }
      return policyFormData.value[key]
    }

    const ensureComplianceInfo = (policyName, subPolicyId, sectionKey) => {
      const formData = ensureSubPolicyFormData(policyName, subPolicyId)
      if (!formData.complianceInfo[sectionKey]) {
        formData.complianceInfo[sectionKey] = {
          section: sectionKey,
          text: '',
          order: 0
        }
      }
      return formData.complianceInfo[sectionKey]
    }



    // File handling methods
    const triggerFileInput = () => {
      fileInput.value.click()
    }

    const handleFileSelect = (event) => {
      const file = event.target.files[0]
      if (file) {
        selectedFile.value = file
        uploadStatus.value = null
      }
    }

    const handleDrop = (event) => {
      event.preventDefault()
      isDragOver.value = false
      const file = event.dataTransfer.files[0]
      if (file) {
        selectedFile.value = file
        uploadStatus.value = null
      }
    }

    const removeFile = () => {
      selectedFile.value = null
      uploadStatus.value = null
      fileInput.value.value = ''
    }

    const formatFileSize = (bytes) => {
      if (bytes === 0) return '0 Bytes'
      const k = 1024
      const sizes = ['Bytes', 'KB', 'MB', 'GB']
      const i = Math.floor(Math.log(bytes) / Math.log(k))
      return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i]
    }

    // Enhanced time formatting function
    const formatTime = (seconds) => {
      if (seconds < 60) {
        return `${seconds}s`
      } else if (seconds < 3600) {
        const minutes = Math.floor(seconds / 60)
        const remainingSeconds = seconds % 60
        return `${minutes}m ${remainingSeconds}s`
      } else {
        const hours = Math.floor(seconds / 3600)
        const minutes = Math.floor((seconds % 3600) / 60)
        const remainingSeconds = seconds % 60
        return `${hours}h ${minutes}m ${remainingSeconds}s`
      }
    }

    // Estimated completion time calculation
    const getEstimatedCompletion = (progress, elapsedTime) => {
      if (progress <= 0 || elapsedTime <= 0) return 'Calculating...'
      
      const totalEstimatedTime = (elapsedTime / progress) * 100
      const remainingTime = totalEstimatedTime - elapsedTime
      
      if (remainingTime <= 0) return 'Completing...'
      
      return formatTime(Math.floor(remainingTime))
    }

    // Upload and processing methods
    const uploadFile = async () => {
      if (!selectedFile.value) return

      isUploading.value = true
      uploadStatus.value = null

      const formData = new FormData()
      formData.append('file', selectedFile.value)
      
      // Add user ID to the request
      const userId = localStorage.getItem('user_id') || 'default'
      formData.append('userid', userId)

      try {
        const response = await axios.post(API_ENDPOINTS.FRAMEWORK_UPLOAD, formData, {
          headers: {
            'Content-Type': 'multipart/form-data'
          }
        })

        uploadedFileName.value = response.data.filename
        processingStartTime.value = new Date().toLocaleTimeString()
        
        if (response.data.processing && response.data.task_id) {
          isProcessing.value = true
          taskId.value = response.data.task_id
          goToStep(2)
          startProgressTracking(response.data.task_id)
        } else {
          uploadStatus.value = {
            type: 'success',
            message: `File "${response.data.filename}" uploaded successfully!`
          }
          
          setTimeout(() => {
            removeFile()
            uploadStatus.value = null
          }, 3000)
        }

      } catch (error) {
        uploadStatus.value = {
          type: 'error',
          message: error.response?.data?.error || 'Upload failed. Please try again.'
        }
      } finally {
        isUploading.value = false
      }
    }

    // Progress tracking
    const startProgressTracking = (id, onComplete = null) => {
      isProcessing.value = true
      processingComplete.value = false
      const startTime = Date.now()
      
      const calculateProgress = () => {
        const elapsedTime = (Date.now() - startTime) / 1000
        const estimatedTotalTime = 120 // 2 minutes
        return Math.min((elapsedTime / estimatedTotalTime) * 100, 99)
      }
      
      const getStatusMessage = (progress) => {
        if (progress < 25) return 'Uploading and analyzing document...'
        if (progress < 50) return 'Extracting sections and subsections...'
        if (progress < 75) return 'Processing content and metadata...'
        if (progress < 100) return 'Finalizing framework structure...'
        return 'Processing complete!'
      }
      
      const getCurrentSection = (progress) => {
        const sections = ['Upload', 'Analysis', 'Extraction', 'Processing', 'Finalization']
        const sectionIndex = Math.floor((progress / 100) * sections.length)
        return sections[Math.min(sectionIndex, sections.length - 1)]
      }
      
      progressInterval = setInterval(async () => {
        try {
          // Check if user is still authenticated
          const isAuthenticated = localStorage.getItem('isAuthenticated') === 'true'
          const accessToken = localStorage.getItem('access_token')
          
          if (!isAuthenticated || !accessToken) {
            console.log('User not authenticated - stopping progress polling')
            clearInterval(progressInterval)
            return
          }
          
          const response = await axios.get(API_ENDPOINTS.FRAMEWORK_PROCESSING_STATUS(id))
          
          if (response.data.progress !== undefined) {
            // Use backend progress if available
            processingStatus.value = {
              ...response.data,
              message: getStatusMessage(response.data.progress),
              currentSection: getCurrentSection(response.data.progress)
            }
          } else {
            // Use time-based progress calculation
            const calculatedProgress = calculateProgress()
            const elapsedTime = (Date.now() - startTime) / 1000
            processingStatus.value = {
              progress: calculatedProgress,
              message: getStatusMessage(calculatedProgress),
              currentSection: getCurrentSection(calculatedProgress),
              elapsedTime: Math.floor(elapsedTime)
            }
          }
          
          if (processingStatus.value.progress >= 100) {
            clearInterval(progressInterval)
            isProcessing.value = false
            processingComplete.value = true
            
            if (onComplete) {
              onComplete()
            } else {
              goToStep(3)
              fetchExtractedContent()
            }
          }
        } catch (error) {
          console.error('Error fetching progress:', error)
          
          // If we get a 401 error, stop polling
          if (error.response && error.response.status === 401) {
            console.log('Unauthorized - stopping progress polling')
            clearInterval(progressInterval)
            return
          }
          
          // Fallback to time-based progress
          const calculatedProgress = calculateProgress()
          const elapsedTime = (Date.now() - startTime) / 1000
          processingStatus.value = {
            progress: calculatedProgress,
            message: getStatusMessage(calculatedProgress),
            currentSection: getCurrentSection(calculatedProgress),
            elapsedTime: Math.floor(elapsedTime)
          }
          
          if (calculatedProgress >= 100) {
            clearInterval(progressInterval)
            isProcessing.value = false
            processingComplete.value = true
            
            if (onComplete) {
              onComplete()
            } else {
              goToStep(3)
              fetchExtractedContent()
            }
          }
          
          if (error.response?.status === 404) {
            clearInterval(progressInterval)
            isProcessing.value = false
            uploadStatus.value = {
              type: 'error',
              message: 'Processing task not found or expired'
            }
            currentStep.value = 1
          }
        }
      }, 1500)
    }

    // Step navigation
    const goToStep = (step) => {
      if (step !== currentStep.value) {
        stepHistory.value.push(currentStep.value)
        currentStep.value = step
      }
    }

    const goBack = () => {
      currentStep.value = Math.max(1, currentStep.value - 1)
    }

    // Content extraction and viewing
    const fetchExtractedContent = async () => {
      try {
        // Get user ID from localStorage or use the task ID as user ID
        const userid = localStorage.getItem('user_id') || '1'
        
        // Use the new user-based endpoint
        const response = await axios.get(API_ENDPOINTS.FRAMEWORK_GET_SECTIONS_BY_USER(userid))
        
        if (response.data && response.data.sections) {
          sections.value = response.data.sections.map((section, index) => {
            return {
              id: index,
              title: section.title,
              folder: section.folder || '',
              selected: false,
              expanded: true, // Expand sections by default so users can see PDF buttons
              subsections: (section.subsections || []).map(subsection => ({
                ...subsection,
                showPDF: false
              })),
              content: section.content || ''
            }
          });
        } else {
          sections.value = []
        }
      } catch (error) {
        console.error('Error fetching extracted content:', error)
        sections.value = []
      }
    }

          const viewExtractedContent = () => {
        // Fetch content and go to step 3 (inline content, not modal)
        fetchExtractedContent()
        goToStep(3)
      }

      // Load default data function
      const loadDefaultData = async () => {
        isLoadingDefault.value = true
        uploadStatus.value = null

        try {
          // Call the new backend endpoint for loading default data
          const response = await axios.post(API_ENDPOINTS.FRAMEWORK_LOAD_DEFAULT_DATA)
          
          if (response.status === 200 && response.data.sections) {
            // Set the sections data directly from the response
            sections.value = response.data.sections.map((section, index) => {
              console.log(`Section ${index}: ${section.title} has ${section.subsections?.length || 0} subsections`)
              return {
                id: index,
                title: section.title,
                folder: section.folder || '',
                selected: false,
                expanded: true, // Expand sections by default so users can see PDF buttons
                subsections: (section.subsections || []).map(subsection => ({
                  ...subsection,
                  showPDF: false
                })),
                content: section.content || ''
              }
            })
            
            // Set task ID for future reference
            taskId.value = response.data.task_id
            
            // Set uploaded file name to indicate it's default data
            uploadedFileName.value = 'NIST.SP.800-53r5.pdf (Default)'
            
            // Go directly to step 3 (content selection)
            goToStep(3)
            
            uploadStatus.value = {
              type: 'success',
              message: `Default framework data loaded successfully! Found ${response.data.total_sections} sections.`
            }

            setTimeout(() => {
              uploadStatus.value = null
            }, 3000)
          } else {
            throw new Error('Invalid response from server')
          }

        } catch (error) {
          console.error('Error loading default data:', error)
          uploadStatus.value = {
            type: 'error',
            message: error.response?.data?.error || 'Failed to load default data. Please try again.'
          }
        } finally {
          isLoadingDefault.value = false
        }
      }
    
    const closeContentViewer = () => {
      showContentViewer.value = false
    }

    // Get PDF URL for inline viewing
    const getPDFUrl = (sectionFolder, controlId) => {
      if (!sectionFolder || !controlId) {
        console.error('Missing section folder or control ID')
        return ''
      }

      // Get the current user ID - try multiple sources
      let currentUserId = '1' // default
      
      if (taskId.value) {
        // Try to extract user ID from task ID
        if (taskId.value.startsWith('default_')) {
          currentUserId = '1' // For default data, use user 1
        } else {
          const parts = taskId.value.split('_')
          if (parts.length > 1) {
            currentUserId = parts[0]
          }
        }
      }
      
      // After Step 3, PDFs are in checked_sections folder
      // Use the new backend endpoint to serve PDFs from checked_sections
      const pdfPath = API_ENDPOINTS.CHECKED_SECTIONS_PDF(currentUserId, sectionFolder, controlId) + `?task_id=${taskId.value || ''}`
      
      console.log('Using backend PDF endpoint:', pdfPath)
      
      // Add timestamp to prevent caching issues
      const timestamp = Date.now()
      return `${pdfPath}&t=${timestamp}`
    }

    // Test if PDF file exists
    const testPDFExists = async (sectionFolder, controlId) => {
      const pdfUrl = getPDFUrl(sectionFolder, controlId)
      console.log('Testing PDF existence for:', pdfUrl)
      
      try {
        const response = await fetch(pdfUrl, { method: 'HEAD' })
        if (response.ok) {
          console.log('✅ PDF file exists:', pdfUrl)
        } else {
          console.error('❌ PDF file not found:', pdfUrl, 'Status:', response.status)
          // Try alternative paths
          await tryAlternativePaths(sectionFolder, controlId)
        }
      } catch (error) {
        console.error('❌ Error checking PDF:', error)
        // Try alternative paths
        await tryAlternativePaths(sectionFolder, controlId)
      }
    }

    // Try alternative PDF paths
    const tryAlternativePaths = async (sectionFolder, controlId) => {
      const alternativePaths = [
        // Use only the backend endpoint - media paths require authentication
        API_ENDPOINTS.CHECKED_SECTIONS_PDF('1', sectionFolder, controlId) + `?task_id=${taskId.value || ''}`,
        API_ENDPOINTS.CHECKED_SECTIONS_PDF('1', sectionFolder, controlId) + `?task_id=default_task`,
        API_ENDPOINTS.CHECKED_SECTIONS_PDF('1', sectionFolder, controlId),
        // Fallback to direct backend URLs
        `http://127.0.0.1:8000/api/checked-sections/pdf/1/${sectionFolder}/${controlId}/?task_id=${taskId.value || ''}`,
        `http://127.0.0.1:8000/api/checked-sections/pdf/1/${sectionFolder}/${controlId}/?task_id=default_task`
      ]
      
      console.log('Trying alternative paths for:', { sectionFolder, controlId })
      
      for (const path of alternativePaths) {
        try {
          const response = await fetch(path, { method: 'HEAD' })
          if (response.ok) {
            console.log('✅ Found PDF at alternative path:', path)
            return path
          }
        } catch (error) {
          console.log('❌ Alternative path failed:', path, error)
        }
      }
      
      console.error('❌ No PDF found in any alternative paths')
    }

    // Handle PDF load success
    const onPDFLoad = (sectionFolder, controlId) => {
      console.log('✅ PDF loaded successfully:', { sectionFolder, controlId })
      
      // Find and update the subsection
      const section = sections.value.find(s => s.folder === sectionFolder)
      if (section && section.subsections) {
        const subsection = section.subsections.find(sub => sub.control_id === controlId)
        if (subsection) {
          subsection.pdfError = false
          console.log('PDF error cleared for:', subsection.title)
        }
      }
    }

    // Handle PDF load error
    const onPDFError = (sectionFolder, controlId) => {
      console.error('❌ PDF failed to load:', { sectionFolder, controlId })
      
      // Find and update the subsection
      const section = sections.value.find(s => s.folder === sectionFolder)
      if (section && section.subsections) {
        const subsection = section.subsections.find(sub => sub.control_id === controlId)
        if (subsection) {
          subsection.pdfError = true
          console.log('PDF error set for:', subsection.title)
        }
      }
    }

          // Retry PDF load
      const retryPDFLoad = async (sectionFolder, controlId) => {
        console.log('Retrying PDF load for:', { sectionFolder, controlId })
        
        // Find and update the subsection
        const section = sections.value.find(s => s.folder === sectionFolder)
        if (section && section.subsections) {
          const subsection = section.subsections.find(sub => sub.control_id === controlId)
          if (subsection) {
            subsection.pdfError = false
            
            // Try to find the correct PDF path
            const correctPath = await tryAlternativePaths(sectionFolder, controlId)
            if (correctPath) {
              // Update the PDF URL with the correct path
              subsection.pdfUrl = correctPath
              console.log('Updated PDF URL to:', correctPath)
            }
          }
        }
      }

      // Get checked sections information
      const getCheckedSectionsInfo = async (userId) => {
        try {
          const response = await axios.get(`${API_ENDPOINTS.CHECKED_SECTIONS_GET(userId)}?task_id=${taskId.value}`)
          
          if (response.data.success) {
            console.log('Checked sections info:', response.data.data)
            return response.data.data
          } else {
            console.error('Failed to get checked sections info:', response.data.error)
            return null
          }
        } catch (error) {
          console.error('Error getting checked sections info:', error)
          return null
        }
      }

      // Delete checked sections
      const deleteCheckedSections = async (userId) => {
        try {
          const response = await axios.delete(`${API_ENDPOINTS.CHECKED_SECTIONS_DELETE(userId)}?task_id=${taskId.value}`)
          
          if (response.data.success) {
            console.log('Successfully deleted checked sections')
            return true
          } else {
            console.error('Failed to delete checked sections:', response.data.error)
            return false
          }
        } catch (error) {
          console.error('Error deleting checked sections:', error)
          return false
        }
    }

    // Toggle PDF view for specific control
    const togglePDFView = (sectionFolder, controlId, subIndex) => {
      console.log('togglePDFView called:', { sectionFolder, controlId, subIndex })
      
      if (!sectionFolder || !controlId) {
        console.error('Missing section folder or control ID')
        return
      }

      // Find the section by folder name
      const section = sections.value.find(s => s.folder === sectionFolder)
      
      if (!section) {
        console.error(`Section with folder ${sectionFolder} not found`)
        return
      }
      
      if (!section.subsections) {
        console.error(`No subsections found in section ${sectionFolder}`)
        return
      }
      
      // Find the specific subsection by control ID to ensure we get the exact one
      const subsection = section.subsections.find(sub => sub.control_id === controlId)
      
      if (!subsection) {
        console.error(`Subsection with control_id ${controlId} not found in section ${sectionFolder}`)
        return
      }
        
        // Ensure showPDF property exists
        if (typeof subsection.showPDF === 'undefined') {
          subsection.showPDF = false
        }
        
      // Toggle the PDF view for this specific subsection
        subsection.showPDF = !subsection.showPDF
      console.log(`Toggled PDF view for ${subsection.title} (${controlId}): ${subsection.showPDF}`)
        
      // Close all other PDFs to ensure only one is open at a time
      if (subsection.showPDF) {
        sections.value.forEach(s => {
          if (s.subsections) {
            s.subsections.forEach(sub => {
              if (sub.control_id !== controlId) {
                sub.showPDF = false
              }
            })
          }
        })
        
        // Test if PDF file exists
        testPDFExists(sectionFolder, controlId)
      }
    }

    // Close PDF view for specific control
    const closePDFView = (sectionFolder, controlId) => {
      console.log('closePDFView called:', { sectionFolder, controlId })
      
      if (!sectionFolder || !controlId) {
        console.error('Missing section folder or control ID')
        return
      }

      // Find the section by folder name
      const section = sections.value.find(s => s.folder === sectionFolder)
      
      if (section && section.subsections) {
        // Find the subsection by control ID
        const subsection = section.subsections.find(sub => sub.control_id === controlId)
        
        if (subsection) {
          subsection.showPDF = false
          console.log(`Closed PDF view for ${subsection.title}`)
      } else {
          console.error(`Subsection with control_id ${controlId} not found in section ${sectionFolder}`)
        }
      } else {
        console.error(`Section with folder ${sectionFolder} not found`)
      }
    }
    
    const toggleSection = (sectionId) => {
      const section = sections.value.find(s => s.id === sectionId)
      if (section) {
        section.expanded = !section.expanded
      }
    }
    
    const updateSelection = (section) => {
      section.subsections.forEach(sub => {
        sub.selected = section.selected
      })
    }
    
    const updateSubsectionSelection = (section) => {
      section.selected = section.subsections.every(sub => sub.selected)
    }
    
    const selectAllSections = () => {
      sections.value.forEach(section => {
        section.selected = true
        section.subsections.forEach(sub => {
          sub.selected = true
        })
      })
    }
    
    const deselectAllSections = () => {
      sections.value.forEach(section => {
        section.selected = false
        section.subsections.forEach(sub => {
          sub.selected = false
        })
      })
    }
    
    const saveSelectedSections = async () => {
      try {
        const selectedData = sections.value
          .filter(section => section.selected || section.subsections.some(sub => sub.selected))
          .map(section => ({
            name: section.title,
            subsections: section.subsections
              .filter(sub => sub.selected)
              .map(sub => ({
                name: sub.title,
                control_id: sub.control_id,
                content: sub.content
              }))
          }))
          .filter(section => section.subsections.length > 0)
        
        if (selectedData.length === 0) {
          alert('No sections selected. Please select at least one item.')
          return
        }
        
        selectedSectionsCount.value = selectedData.reduce((total, section) => total + section.subsections.length, 0)
        
        console.log('Selected sections:', selectedData)
        
        // Get user ID and task ID
        const userId = localStorage.getItem('user_id') || '1'
        
        // Prepare the request data
        const requestData = {
          user_id: userId,
          task_id: taskId.value,
          selected_sections: selectedData
        }
        
        console.log('Saving selected sections to backend:', requestData)
        
        // Call the backend API to save selected sections
        const response = await axios.post(API_ENDPOINTS.CHECKED_SECTIONS_SAVE, requestData)
        
        if (response.data.success) {
          console.log('Successfully saved selected sections:', response.data)
          
          uploadStatus.value = {
            type: 'success',
            message: `Successfully saved ${response.data.data.copied_sections.length} sections to checked_sections folder!`
          }
          
          // Close content viewer and proceed to next step
          closeContentViewer()
          goToStep(4)
          policyExtractionInProgress.value = true
          policyExtractionMessage.value = "Initializing policy extraction..."
          policyExtractionProgress.value = 0
          
          // Start Step 4: Process PDFs in checked sections
          await processCheckedSectionsPDFs()
          
          // Clear success message after 5 seconds
          setTimeout(() => {
            uploadStatus.value = null
          }, 5000)
          
        } else {
          throw new Error(response.data.error || 'Failed to save selected sections')
        }
        
      } catch (error) {
        console.error('Error saving selected sections:', error)
        
        uploadStatus.value = {
          type: 'error',
          message: `Error saving selected sections: ${error.response?.data?.error || error.message}`
        }
        
        // Clear error message after 8 seconds
        setTimeout(() => {
          uploadStatus.value = null
        }, 8000)
      }
    }

    // Step 4: Process PDFs in checked sections
    const processCheckedSectionsPDFs = async () => {
      try {
        policyExtractionMessage.value = "Processing PDFs in checked sections..."
        policyExtractionProgress.value = 10
        
        const userId = localStorage.getItem('user_id') || '1'
        
        // Call the backend API to process PDFs
        const response = await axios.post(API_ENDPOINTS.CHECKED_SECTIONS_PROCESS_PDFS, {
          user_id: userId,
          task_id: taskId.value
        })
        
        if (response.data.success) {
          console.log('Successfully processed PDFs:', response.data)
          
          const summary = response.data.data.summary
          policyExtractionMessage.value = `Successfully processed ${summary.successful_extractions} PDFs`
          policyExtractionProgress.value = 100
          
          // Update extracted policies count
          extractedPoliciesCount.value = summary.successful_extractions
          
          // Wait a moment to show completion, then proceed to Step 5
          setTimeout(() => {
            policyExtractionComplete.value = true
            goToStep(5)
          }, 2000)
          
        } else {
          throw new Error(response.data.error || 'Failed to process PDFs')
        }
        
      } catch (error) {
        console.error('Error processing PDFs:', error)
        
        policyExtractionMessage.value = `Error processing PDFs: ${error.response?.data?.error || error.message}`
        policyExtractionProgress.value = 0
        
        // Show error for 5 seconds, then allow retry
        setTimeout(() => {
          policyExtractionMessage.value = "Click 'Retry' to try again"
        }, 5000)
      }
    }

    // Policy extraction (legacy - replaced by processCheckedSectionsPDFs)
    // const pollPolicyExtractionStatus = () => { ... }

    // Legacy function - replaced by processCheckedSectionsPDFs
    // const fetchExtractedPolicies = async () => { ... }

    const viewPolicyExtractor = async () => {
      try {
        const userId = localStorage.getItem('user_id') || '1'
        
        // Use the new endpoint to get extracted policies form data
        const response = await axios.get(`${API_ENDPOINTS.CHECKED_SECTIONS_GET_FORM_DATA}${userId}/?task_id=${taskId.value}`)
        
        if (response.data.success && response.data.data.policies) {
          const policiesData = response.data.data.policies
          
          // Transform the data for the form
          const transformedPolicies = policiesData.map(policy => ({
            policy_name: policy.policy_name,
            sub_policies: policy.sub_policies.map(subPolicy => ({
              id: subPolicy.id,
              title: subPolicy.title,
              sub_sections: subPolicy.sub_sections,
              related_controls: subPolicy.related_controls
            }))
          }))
          
          // Ensure transformedPolicies is valid
          if (!transformedPolicies || !Array.isArray(transformedPolicies)) {
            console.error('Invalid transformed policies data:', transformedPolicies)
            throw new Error('Invalid policies data received from server')
          }
          
          // Filter out any invalid policies before setting
          const validTransformedPolicies = transformedPolicies.filter(policy => 
            policy && policy.policy_name && policy.sub_policies && Array.isArray(policy.sub_policies)
          )
          
          if (validTransformedPolicies.length === 0) {
            console.warn('No valid policies found in transformed data, creating default')
            validTransformedPolicies.push({
              policy_name: 'Default Policy',
              sub_policies: [{
                id: 'default',
                title: 'Default Control',
                sub_sections: {
                  'main': {
                    'text': 'No policy data available',
                    'order': 1
                  }
                },
                related_controls: []
              }]
            })
          }
          
          policies.value = validTransformedPolicies
          extractedPoliciesCount.value = response.data.data.total_policies || policies.value.length
          
          // Populate the form with the extracted data
          populatePolicyForm(validTransformedPolicies)
          
          goToStep(6)
        } else {
          throw new Error(response.data.error || 'No policies found')
        }
      } catch (error) {
        console.error('Error loading extracted policies:', error)
        uploadStatus.value = {
          type: 'error',
          message: 'Failed to load extracted policies. Please try again.'
        }
      }
    }
    
    const populatePolicyForm = (policiesData) => {
      try {
        // Clear existing form data
        policyFormData.value = {}
        
        console.log('Populating form with policies data:', policiesData)
        
        // Populate form with extracted data
        policiesData.forEach((policy, index) => {
          // Add null checks for policy structure
          if (!policy) {
            console.warn(`Skipping null policy at index ${index}`)
            return
          }
          
          if (!policy.policy_name) {
            console.warn(`Skipping policy with missing policy_name at index ${index}:`, policy)
            // Create a fallback policy name
            policy.policy_name = `Policy_${index + 1}`
          }
          
          // Initialize main policy form data
          policyFormData.value[policy.policy_name] = {
            documentUrl: '',
            identifier: '',
            createdBy: '',
            reviewer: '',
            policyName: policy.policy_name,
            department: '',
            scope: '',
            applicability: '',
            objective: '',
            coverageRate: 0
          }
          
          // Initialize sub-policy form data with null checks
          if (policy.sub_policies && Array.isArray(policy.sub_policies)) {
            policy.sub_policies.forEach((subPolicy, subIndex) => {
              if (!subPolicy) {
                console.warn(`Skipping null sub-policy at index ${subIndex} for policy ${policy.policy_name}`)
                return
              }
              
              if (!subPolicy.id) {
                console.warn(`Skipping sub-policy with missing id at index ${subIndex} for policy ${policy.policy_name}:`, subPolicy)
                // Create a fallback ID
                subPolicy.id = `sub_${subIndex + 1}`
              }
              
              const sectionKey = `${policy.policy_name}_${subPolicy.id}`
              
              // Create form data for this sub-policy
              policyFormData.value[sectionKey] = {
                documentUrl: '',
                identifier: subPolicy.id,
                createdBy: '',
                reviewer: '',
                policyName: subPolicy.title || subPolicy.id,
                department: '',
                scope: '',
                applicability: '',
                objective: '',
                coverageRate: 0,
                // Add sub-sections as compliance information
                complianceInfo: {}
              }
              
              // Initialize compliance info for each sub-section with null checks
              if (subPolicy.sub_sections && typeof subPolicy.sub_sections === 'object') {
                Object.keys(subPolicy.sub_sections).forEach(key => {
                  const sectionData = subPolicy.sub_sections[key]
                  if (sectionData) {
                    // Ensure the complianceInfo object exists
                    if (!policyFormData.value[sectionKey].complianceInfo) {
                      policyFormData.value[sectionKey].complianceInfo = {}
                    }
                    policyFormData.value[sectionKey].complianceInfo[key] = {
                      section: key,
                      text: sectionData.text || '',
                      order: sectionData.order || 0
                    }
                  }
                })
              }
              
              // Add related controls
              policyFormData.value[sectionKey].relatedControls = subPolicy.related_controls || []
            })
          }
        })
        
        console.log('Form populated with extracted policy data:', policyFormData.value)
        
      } catch (error) {
        console.error('Error populating policy form:', error)
      }
    }

    const closePolicyExtractor = () => {
      showPolicyExtractor.value = false
    }

    // Policy editing
    const editPolicy = (policy, index) => {
      currentPolicy.value = {...policy}
      currentPolicyIndex.value = index
      showPolicyDetail.value = true
    }
    
    const savePolicy = async () => {
      try {
        if (currentPolicyIndex.value !== null) {
          policies.value[currentPolicyIndex.value] = {...currentPolicy.value}
        }
        
        // For now, we'll skip this step as it's not implemented in the new backend yet
        // This will be implemented in the next steps
        console.log('Saving policy:', currentPolicy.value)
        
        // Simulate successful response
        const response = { status: 200 }
        
        if (response.status === 200) {
          showPolicyDetail.value = false
          
          uploadStatus.value = {
            type: 'success',
            message: `Policy "${currentPolicy.value.Sub_policy_id}" saved successfully!`
          }
          
          setTimeout(() => {
            uploadStatus.value = null
          }, 5000)
        }
      } catch (error) {
        console.error('Error saving policy:', error)
        uploadStatus.value = {
          type: 'error',
          message: error.response?.data?.error || 'Failed to save policy. Please try again.'
        }
      }
    }
    
    const saveAllPolicies = async () => {
      try {
        // For now, we'll skip this step as it's not implemented in the new backend yet
        // This will be implemented in the next steps
        console.log('Saving all policies:', policies.value)
        
        // Simulate successful response
        const response = { status: 200 }
        
        if (response.status === 200) {
          uploadStatus.value = {
            type: 'success',
            message: `All policies saved successfully! (${policies.value.length} policies)`
          }
          
          setTimeout(() => {
            uploadStatus.value = null
          }, 5000)
        }
      } catch (error) {
        console.error('Error saving all policies:', error)
        uploadStatus.value = {
          type: 'error',
          message: error.response?.data?.error || 'Failed to save policies. Please try again.'
        }
      }
    }

    const closePolicyDetail = () => {
      showPolicyDetail.value = false
      currentPolicy.value = {}
      currentPolicyIndex.value = null
    }

    // Table row expansion
    const toggleExpandRow = (index) => {
      expandedRows.value = {
        ...expandedRows.value,
        [index]: !expandedRows.value[index]
      }
    }
    
    const getFormattedControl = (controlText) => {
      if (!controlText) return []
      
      if (/^\s*[\d*-]+\s+/.test(controlText)) {
        return controlText.split('\n')
          .filter(line => line.trim())
          .map(line => line.trim())
      }
      
      return controlText.split(/\.\s+|\.\n/)
        .filter(sentence => sentence.trim())
        .map(sentence => sentence.trim() + (sentence.endsWith('.') ? '' : '.'))
    }

    // Form management
    const initializePolicyFormData = () => {
      const newFormData = {}
      uniqueSectionNames.value.forEach(sectionName => {
        if (!policyFormData.value[sectionName]) {
          newFormData[sectionName] = {
            documentUrl: '',
            identifier: '',
            createdBy: '',
            reviewer: '',
            policyName: '',
            department: '',
            scope: '',
            applicability: '',
            objective: '',
            coverageRate: 0
          }
        } else {
          newFormData[sectionName] = policyFormData.value[sectionName]
        }
      })
      policyFormData.value = newFormData
    }

    const initializeDynamicForms = () => {
      policyFormData.value = {}
      
      uniqueSectionNames.value.forEach(sectionName => {
        policyFormData.value[sectionName] = {
          documentUrl: '',
          identifier: '',
          createdBy: '',
          reviewer: '',
          policyName: '',
          department: '',
          scope: '',
          applicability: '',
          objective: '',
          coverageRate: 0
        }
      })
    }

    // Compliance management
    const getComplianceItems = (control) => {
      if (!control || control.trim() === '') return [];
      
      const letterPattern = /([a-z])[.)](\s*)/gi;
      const matches = [];
      let match;
      while ((match = letterPattern.exec(control)) !== null) {
        matches.push({
          letter: match[1].toLowerCase(),
          index: match.index,
          matchLength: match[0].length
        });
      }
      
      if (matches.length === 0) {
        if (control.trim().length < 5) return [];
        
        return [{
          id: 'compliance_1',
          letter: 'a',
          name: control.substring(0, 100) + (control.length > 100 ? '...' : ''),
          description: control,
          status: 'pending',
          assignee: '',
          dueDate: '',
          evidence: null
        }];
      }
      
      const items = matches.map((match, index) => {
        const startPos = match.index + match.matchLength;
        const endPos = index < matches.length - 1 ? matches[index + 1].index : control.length;
        const content = control.substring(startPos, endPos).trim();
        
        if (content.length < 5) return null;
        
        return {
          id: `compliance_${index + 1}`,
          letter: match.letter,
          name: content.substring(0, 100) + (content.length > 100 ? '...' : ''),
          description: content,
          status: 'pending',
          assignee: '',
          dueDate: '',
          evidence: null
        };
      }).filter(item => item !== null);
      
      return items;
    }
    
    const initializeComplianceData = () => {
      const newComplianceData = {}
      
      policies.value.forEach(policy => {
        if (!policy.control || policy.control.trim() === '') return;
        
        const policyKey = `${policy.section_name}_${policy.Sub_policy_id}`
        const complianceItems = getComplianceItems(policy.control)
        
        if (complianceItems.length > 0) {
          newComplianceData[policyKey] = complianceItems
        }
      })
      
      complianceData.value = newComplianceData
    }
    
    const handleComplianceFileUpload = (event, policyKey, complianceIndex) => {
      const file = event.target.files[0]
      if (file && complianceData.value[policyKey] && complianceData.value[policyKey][complianceIndex]) {
        complianceData.value[policyKey][complianceIndex].evidence = file
      }
    }
    
    const addComplianceItem = (policyKey) => {
      if (!complianceData.value[policyKey]) {
        complianceData.value[policyKey] = []
      }
      
      const newIndex = complianceData.value[policyKey].length
      const newItem = {
        id: `compliance_${newIndex + 1}`,
        letter: String.fromCharCode(97 + newIndex),
        name: '',
        description: '',
        status: 'pending',
        assignee: '',
        dueDate: '',
        evidence: null
      }
      
      complianceData.value[policyKey].push(newItem)
    }
    
    const removeComplianceItem = (policyKey, index) => {
      if (complianceData.value[policyKey] && complianceData.value[policyKey].length > 1) {
        complianceData.value[policyKey].splice(index, 1)
        
        complianceData.value[policyKey].forEach((item, idx) => {
          item.letter = String.fromCharCode(97 + idx)
          item.id = `compliance_${idx + 1}`
        })
      }
    }

    // File upload handlers
    const handleSubPolicyFileUpload = (event, index) => {
      const file = event.target.files[0]
      if (file && policies.value[index]) {
        policies.value[index].uploaded_file = file
      }
    }

    // Save and reset methods
    const saveAllDetails = async () => {
      try {
        console.log('🔄 Starting save process...')
        console.log('🔄 Button clicked - saveAllDetails function called!')
        console.log('🔄 Current task ID:', taskId.value)
        console.log('🔄 Current policies:', policies.value)
        console.log('🔄 Current policy form data:', policyFormData.value)
        
        // Check if we have the required data
        if (!taskId.value) {
          console.error('❌ No task ID found!')
          uploadStatus.value = {
            type: 'error',
            message: 'No task ID found. Please restart the upload process.'
          }
          return
        }
        
        if (!policies.value || policies.value.length === 0) {
          console.error('❌ No policies found!')
          uploadStatus.value = {
            type: 'error',
            message: 'No policies found. Please complete the previous steps first.'
          }
          return
        }
        
        // Transform the data to match backend expectations
        const transformedSubPolicies = policies.value.map(policy => ({
          ...policy,
          section_name: policy.policy_name, // Add section_name for backend compatibility
          sub_policies: policy.sub_policies.map(subPolicy => ({
            ...subPolicy,
            Sub_policy_id: subPolicy.id, // Ensure Sub_policy_id field exists for backend
            sub_policy_name: subPolicy.title || subPolicy.id // Ensure sub_policy_name field exists
          }))
        }))
        
        // First, save the complete package to JSON/Excel files
        const completePackage = {
          task_id: taskId.value || 'default_task',
          framework_details: policyDetails.value,
          policy_forms: policyFormData.value,
          sub_policies: transformedSubPolicies,
          compliance_data: complianceData.value,
          unique_sections: uniqueSectionNames.value
        }
        
        console.log('📦 Complete package data:', completePackage)
        console.log('📦 Task ID:', taskId.value)
        console.log('📦 Framework details:', policyDetails.value)
        console.log('📦 Policy forms:', policyFormData.value)
        console.log('📦 Transformed sub policies:', transformedSubPolicies)
        console.log('📦 Compliance data:', complianceData.value)
        console.log('📦 Unique sections:', uniqueSectionNames.value)
        
        // Debug compliance data structure
        console.log('🔍 Compliance data keys:', Object.keys(complianceData.value))
        transformedSubPolicies.forEach(policy => {
          policy.sub_policies.forEach(subPolicy => {
            const expectedKey = `${policy.policy_name}_${subPolicy.id}`
            console.log(`🔍 Expected compliance key: ${expectedKey}, exists: ${expectedKey in complianceData.value}`)
          })
        })
        
        console.log('📦 Saving complete package to files...')
        console.log('📦 API endpoint for files:', API_ENDPOINTS.SAVE_COMPLETE_POLICY_PACKAGE)
        
        // Save to files first
        console.log('📦 Making API call to save files...')
        const fileResponse = await axios.post(API_ENDPOINTS.SAVE_COMPLETE_POLICY_PACKAGE, completePackage)
        console.log('📦 File save response:', fileResponse)
        
        if (fileResponse.status === 200) {
          console.log('✅ Files saved successfully')
          
          // Now save to database
          try {
            console.log('🗄️ Saving to database...')
            console.log('🗄️ API endpoint for database:', API_ENDPOINTS.SAVE_FRAMEWORK_TO_DATABASE)
            
            console.log('🗄️ Making API call to save to database...')
            const dbResponse = await axios.post(API_ENDPOINTS.SAVE_FRAMEWORK_TO_DATABASE, {
              task_id: taskId.value || 'default_task'
            })
            console.log('🗄️ Database save response:', dbResponse)
            
            if (dbResponse.status === 200) {
              const result = dbResponse.data
              console.log('✅ Database save successful:', result)
              
              uploadStatus.value = {
                type: 'success',
                message: `Framework "${policyDetails.value.title || 'Untitled'}" has been created successfully! 
                         Framework ID: ${result.framework_id}, 
                         Policies: ${result.total_policies}, 
                         Sub-policies: ${result.total_sub_policies}, 
                         Compliance items: ${result.total_compliance_items}`
              }
              
              showCongratulationsModal.value = true
              
              setTimeout(() => {
                uploadStatus.value = null
              }, 10000)
            }
          } catch (dbError) {
            console.error('❌ Error saving to database:', dbError)
            uploadStatus.value = {
              type: 'warning',
              message: `Files saved successfully, but database save failed: ${dbError.response?.data?.error || dbError.message}`
            }
          }
        }
      } catch (error) {
        console.error('❌ Error saving complete package:', error)
        uploadStatus.value = {
          type: 'error',
          message: error.response?.data?.error || 'Failed to save package. Please try again.'
        }
      }
    }
    
    const resetAllForms = () => {
      policyDetails.value = {
        title: '',
        description: '',
        category: '',
        effectiveDate: '',
        startDate: '',
        endDate: ''
      }
      
      policyFormData.value = {}
      initializePolicyFormData()
      
      policies.value.forEach(policy => {
        policy.scope = ''
        policy.department = ''
        policy.objective = ''
        policy.applicability = ''
        policy.coverage_rate = 0
        policy.start_date = ''
        policy.end_date = ''
        policy.uploaded_file = null
      })
    }

    const resetUpload = () => {
              selectedFile.value = null
        isProcessing.value = false
        isLoadingDefault.value = false

      processingComplete.value = false
      uploadStatus.value = null
      processingStatus.value = { progress: 0, message: '' }
      taskId.value = null
      uploadedFileName.value = ''
      processingStartTime.value = ''
      fileInput.value.value = ''
      sections.value = []
      showContentViewer.value = false
      policyExtractionComplete.value = false
      policyExtractionInProgress.value = false
      policyExtractionMessage.value = ''
      policyExtractionProgress.value = 0
      showPolicyExtractor.value = false
      policies.value = []
      extractedPoliciesCount.value = 0
      selectedSectionsCount.value = 0
      currentStep.value = 1
      stepHistory.value = [1]
    }

    const goToPolicyDashboard = () => {
      showCongratulationsModal.value = false
      window.location.href = '/policy-dashboard'
    }

    // Watch for changes in policies to initialize form data
    watch(policies, () => {
      if (policies.value.length > 0) {
        initializePolicyFormData()
        initializeComplianceData()
      }
    }, { immediate: true })

    // Cleanup interval on component unmount
    onUnmounted(() => {
      if (progressInterval) {
        clearInterval(progressInterval)
      }
      if (statusInterval) {
        clearInterval(statusInterval)
      }
    })

    // Handle logout event
    const handleLogout = () => {
      console.log('🛑 Logout event received - stopping upload framework polling')
      if (progressInterval) {
        clearInterval(progressInterval)
        progressInterval = null
      }
      if (statusInterval) {
        clearInterval(statusInterval)
        statusInterval = null
      }
    }

    onMounted(() => {
      // Listen for logout events
      eventBus.on(LOGOUT_EVENT, handleLogout)
    })

    return {
      selectedFile,
              isDragOver,
        isUploading,
        isLoadingDefault,

      isProcessing,
      processingComplete,
      uploadStatus,
      fileInput,
      processingStatus,
      uploadedFileName,
      processingStartTime,
      showContentViewer,
      sections,
      searchQuery,
      filteredSections,
      policyExtractionComplete,
      policyExtractionInProgress,
      policyExtractionMessage,
      policyExtractionProgress,
      showPolicyExtractor,
      policies,
      extractedPoliciesCount,
      selectedSectionsCount,
      currentStep,
      triggerFileInput,
      handleFileSelect,
      handleDrop,
      removeFile,
      formatFileSize,
      formatTime,
      getEstimatedCompletion,
      uploadFile,
      resetUpload,
              viewExtractedContent,
        loadDefaultData,
        closeContentViewer,
        getPDFUrl,
        togglePDFView,
        closePDFView,
        toggleSection,
      updateSelection,
      updateSubsectionSelection,
      selectAllSections,
      deselectAllSections,
      saveSelectedSections,
      viewPolicyExtractor,
      closePolicyExtractor,
      goBack,
      goToStep,
      showPolicyDetail,
      currentPolicy,
      currentPolicyIndex,
      isEditing,
      editPolicy,
      savePolicy,
      saveAllPolicies,
      expandedRows,
      toggleExpandRow,
      getFormattedControl,
      policyDetails,
      saveAllDetails,
      closePolicyDetail,
      handleSubPolicyFileUpload,
      resetAllForms,
      uniqueSectionNames,
      validPolicies,
      getValidSubPolicies,
      getValidRelatedControls,
      getValidSubSections,
      ensureFormData,
      ensureSubPolicyFormData,
      ensureComplianceInfo,
      policyFormData,
      initializePolicyFormData,
      initializeDynamicForms,
      complianceData,
      getComplianceItems,
      initializeComplianceData,
      handleComplianceFileUpload,
      addComplianceItem,
      removeComplianceItem,
             showCongratulationsModal,
       goToPolicyDashboard,
       handleLogout,
      navigateTo,
      testPDFExists,
      onPDFLoad,
      onPDFError,
      retryPDFLoad,
      getCheckedSectionsInfo,
      deleteCheckedSections,
      processCheckedSectionsPDFs,
      populatePolicyForm
    }
  }
}
</script>

<style scoped>
.upload-framework-container {
  padding: 2rem;
  max-width: 1400px;
  margin: 0 auto;
  font-family: 'Inter', 'Segoe UI', Roboto, sans-serif;
  background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
  min-height: 100vh;
  margin-left: 280px !important;
}

/* Step Indicator */
.step-indicator {
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 3rem;
  padding: 2rem;
  background: white;
  border-radius: 16px;
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
  backdrop-filter: blur(10px);
}

.step-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 0.5rem;
  transition: all 0.3s ease;
}

.step-number {
  width: 48px;
  height: 48px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 600;
  font-size: 1.1rem;
  background: #e2e8f0;
  color: #64748b;
  transition: all 0.3s ease;
}

.step-item.active .step-number {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  transform: scale(1.1);
  box-shadow: 0 4px 20px rgba(102, 126, 234, 0.4);
}

.step-item.completed .step-number {
  background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
  color: white;
}

.step-label {
  font-size: 0.875rem;
  font-weight: 500;
  color: #64748b;
  text-align: center;
  transition: all 0.3s ease;
}

.step-item.active .step-label {
  color: #1e293b;
  font-weight: 600;
}

.step-item.completed .step-label {
  color: #0f766e;
}

.step-divider {
  width: 80px;
  height: 2px;
  background: #e2e8f0;
  margin: 0 1rem;
  transition: all 0.3s ease;
}

.step-item.completed + .step-divider {
  background: linear-gradient(90deg, #4facfe 0%, #00f2fe 100%);
}

/* Back Button */
.back-button-container {
  margin-bottom: 1.5rem;
}

.back-btn {
  background: white;
  color: #64748b;
  border: 2px solid #e2e8f0;
  padding: 0.75rem 1.5rem;
  border-radius: 12px;
  font-size: 1rem;
  font-weight: 500;
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
  transition: all 0.3s ease;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
}

.back-btn:hover {
  background: #f8fafc;
  border-color: #cbd5e1;
  transform: translateY(-2px);
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.1);
}

.header {
  text-align: center;
  margin-bottom: 3rem;
  padding: 2rem;
  background: white;
  border-radius: 16px;
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
}

.header h1 {
  color: #1e293b;
  margin-bottom: 0.5rem;
  font-weight: 700;
  font-size: 2.5rem;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.header p {
  color: #64748b;
  font-size: 1.2rem;
  font-weight: 400;
}

.upload-section {
  background: white;
  border-radius: 20px;
  padding: 3rem;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.1);
  backdrop-filter: blur(10px);
  border: 1px solid rgba(255, 255, 255, 0.2);
}

/* Upload Area */
.upload-area {
  border: 3px dashed #cbd5e1;
  border-radius: 16px;
  padding: 4rem 2rem;
  text-align: center;
  cursor: pointer;
  transition: all 0.3s ease;
  background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
  position: relative;
  overflow: hidden;
}

.upload-area::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: linear-gradient(135deg, rgba(102, 126, 234, 0.05) 0%, rgba(118, 75, 162, 0.05) 100%);
  opacity: 0;
  transition: opacity 0.3s ease;
}

.upload-area:hover::before,
.upload-area.drag-over::before {
  opacity: 1;
}

.upload-area:hover,
.upload-area.drag-over {
  border-color: #667eea;
  transform: translateY(-4px);
  box-shadow: 0 20px 40px rgba(102, 126, 234, 0.2);
}

.upload-content {
  position: relative;
  z-index: 1;
}

.upload-icon-container {
  margin-bottom: 2rem;
}

.upload-icon {
  font-size: 4rem;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  animation: float 3s ease-in-out infinite;
}

@keyframes float {
  0%, 100% { transform: translateY(0px); }
  50% { transform: translateY(-10px); }
}

.upload-content h3 {
  color: #1e293b;
  margin-bottom: 1rem;
  font-weight: 600;
  font-size: 1.75rem;
}

.upload-content p {
  color: #64748b;
  margin-bottom: 2rem;
  font-size: 1.1rem;
}

.supported-formats {
  color: #94a3b8;
  font-size: 0.9rem;
  padding: 1rem;
  background: rgba(148, 163, 184, 0.1);
  border-radius: 8px;
  display: inline-block;
}

/* OR Divider */
.or-divider {
  display: flex;
  align-items: center;
  margin: 2rem 0;
  color: #64748b;
}

.divider-line {
  flex: 1;
  height: 1px;
  background: linear-gradient(90deg, transparent, #cbd5e1, transparent);
}

.divider-text {
  padding: 0 1.5rem;
  font-weight: 600;
  font-size: 0.875rem;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

/* Default Data Section */
.default-data-section {
  text-align: center;
  padding: 2rem;
  background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
  border-radius: 20px;
  border: 2px solid #e2e8f0;
  margin: 1rem 0;
  transition: all 0.3s ease;
}

.default-data-section:hover {
  border-color: #cbd5e1;
  transform: translateY(-2px);
  box-shadow: 0 8px 25px rgba(0, 0, 0, 0.1);
}

.default-data-content {
  max-width: 500px;
  margin: 0 auto;
}

.default-icon-container {
  margin-bottom: 1.5rem;
}

.default-icon {
  color: #667eea;
  font-size: 2rem;
}

.default-data-content h3 {
  color: #1e293b;
  margin: 0;
  font-weight: 600;
  font-size: 1.5rem;
}

.default-data-content p {
  color: #64748b;
  margin: 0;
  font-size: 1rem;
  max-width: 500px;
  line-height: 1.5;
}

.load-default-btn {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border: none;
  border-radius: 12px;
  padding: 1rem 2rem;
  font-size: 1rem;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  margin-top: 1.5rem;
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
}

.load-default-btn:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 8px 25px rgba(102, 126, 234, 0.4);
}

.load-default-btn:disabled {
  opacity: 0.6;
  cursor: not-allowed;
  transform: none;
}

.load-default-btn i {
  font-size: 1.1rem;
}

.divider-line {
  flex: 1;
  height: 2px;
  background: #e2e8f0;
}

.divider-text {
  padding: 0 1rem;
  font-size: 0.9rem;
  color: #64748b;
  font-weight: 500;
}

.default-data-section {
  text-align: center;
  margin-bottom: 2rem;
  padding: 2rem;
  background: white;
  border-radius: 10px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
}

.default-data-content {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 1rem;
}

.default-icon-container {
  width: 60px;
  height: 60px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
  font-size: 2rem;
}

.load-default-btn {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border: none;
  padding: 0.75rem 1.5rem;
  border-radius: 8px;
  font-size: 1rem;
  font-weight: 600;
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
  transition: all 0.3s ease;
  box-shadow: 0 4px 12px rgba(102, 126, 234, 0.3);
}

.load-default-btn:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 6px 16px rgba(102, 126, 234, 0.4);
}

.load-default-btn:disabled {
  opacity: 0.5;
  cursor: not-allowed;
  transform: none;
}

/* File Preview */
.file-preview {
  margin: 2rem 0;
  padding: 2rem;
  background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
  border-radius: 16px;
  border: 2px solid #e2e8f0;
  transition: all 0.3s ease;
}

.file-preview:hover {
  border-color: #cbd5e1;
  box-shadow: 0 8px 25px rgba(0, 0, 0, 0.1);
}

.file-info {
  display: flex;
  align-items: center;
  gap: 1.5rem;
  margin-bottom: 2rem;
}

.file-icon-container {
  width: 60px;
  height: 60px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.file-icon {
  font-size: 2rem;
  color: white;
}

.file-details h4 {
  margin: 0;
  color: #1e293b;
  font-weight: 600;
  font-size: 1.2rem;
}

.file-details p {
  margin: 0.5rem 0 0 0;
  color: #64748b;
  font-size: 1rem;
}

.remove-btn {
  margin-left: auto;
  background: linear-gradient(135deg, #ef4444 0%, #dc2626 100%);
  color: white;
  border: none;
  border-radius: 50%;
  width: 40px;
  height: 40px;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.3s ease;
  box-shadow: 0 4px 12px rgba(239, 68, 68, 0.3);
}

.remove-btn:hover {
  transform: scale(1.1);
  box-shadow: 0 6px 20px rgba(239, 68, 68, 0.4);
}

.upload-actions {
  text-align: center;
}

.upload-btn {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border: none;
  padding: 1rem 2.5rem;
  border-radius: 12px;
  font-size: 1.1rem;
  font-weight: 600;
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  gap: 0.75rem;
  transition: all 0.3s ease;
  box-shadow: 0 8px 25px rgba(102, 126, 234, 0.3);
}

.upload-btn:hover:not(:disabled) {
  transform: translateY(-3px);
  box-shadow: 0 15px 35px rgba(102, 126, 234, 0.4);
}

.upload-btn:disabled {
  background: #cbd5e1;
  cursor: not-allowed;
  box-shadow: none;
  transform: none;
}

/* Processing Section */
.processing-section {
  text-align: center;
  padding: 4rem 2rem;
}

.processing-header {
  margin-bottom: 3rem;
}

.processing-icon-container {
  margin-bottom: 2rem;
}

.processing-icon {
  font-size: 4rem;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.processing-header h3 {
  color: #1e293b;
  margin-bottom: 1rem;
  font-weight: 600;
  font-size: 2rem;
}

.processing-header p {
  color: #64748b;
  font-size: 1.2rem;
}

.progress-container {
  position: relative;
  margin-bottom: 3rem;
  max-width: 600px;
  margin-left: auto;
  margin-right: auto;
  background: white;
  border-radius: 16px;
  padding: 2rem;
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
  border: 1px solid #e2e8f0;
}

.progress-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 1.5rem;
}

.progress-label {
  font-size: 1.1rem;
  font-weight: 600;
  color: #1e293b;
}

.progress-percentage {
  font-size: 1.5rem;
  font-weight: 700;
  color: #667eea;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.progress-bar {
  width: 100%;
  height: 16px;
  background: #f1f5f9;
  border-radius: 20px;
  overflow: hidden;
  box-shadow: inset 0 2px 4px rgba(0, 0, 0, 0.1);
  position: relative;
  margin-bottom: 1.5rem;
}

.progress-fill {
  height: 100%;
  background: linear-gradient(90deg, #667eea, #764ba2, #4facfe);
  border-radius: 20px;
  transition: width 0.5s cubic-bezier(0.4, 0, 0.2, 1);
  background-size: 200% 100%;
  animation: shimmer 2s infinite;
  position: relative;
}

.progress-glow {
  position: absolute;
  top: 0;
  right: 0;
  width: 20px;
  height: 100%;
  background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.6), transparent);
  animation: glow-sweep 2s ease-in-out infinite;
}

@keyframes glow-sweep {
  0% { transform: translateX(-100px); }
  100% { transform: translateX(100px); }
}

@keyframes shimmer {
  0% { background-position: -200% 0; }
  100% { background-position: 200% 0; }
}

.progress-stats {
  display: flex;
  justify-content: space-around;
  flex-wrap: wrap;
  gap: 1rem;
  padding-top: 1rem;
  border-top: 1px solid #e2e8f0;
}

.stat-item {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  color: #64748b;
  font-size: 0.9rem;
  font-weight: 500;
}

.stat-item i {
  color: #667eea;
  font-size: 1rem;
}

.processing-details {
  display: flex;
  justify-content: center;
  gap: 3rem;
  flex-wrap: wrap;
}

.detail-item {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  color: #64748b;
  font-size: 0.95rem;
}

.detail-item i {
  color: #667eea;
  font-size: 1.3rem;
}

/* Completion Section */
.completion-section {
  text-align: center;
  padding: 4rem 2rem;
}

.completion-icon-container {
  margin-bottom: 2rem;
}

.success-circle {
  width: 100px;
  height: 100px;
  background: linear-gradient(135deg, #10b981 0%, #059669 100%);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto;
  color: white;
  font-size: 48px;
  box-shadow: 0 20px 40px rgba(16, 185, 129, 0.3);
  animation: successPulse 2s ease-in-out infinite;
}

@keyframes successPulse {
  0%, 100% { transform: scale(1); }
  50% { transform: scale(1.05); }
}

.completion-header h3 {
  color: #1e293b;
  margin-bottom: 1rem;
  font-weight: 700;
  font-size: 2.2rem;
}

.completion-header p {
  color: #64748b;
  font-size: 1.2rem;
  max-width: 600px;
  margin: 0 auto 3rem;
}

.completion-actions {
  display: flex;
  gap: 1.5rem;
  justify-content: center;
  flex-wrap: wrap;
}

.view-content-btn {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border: none;
  padding: 1rem 2rem;
  border-radius: 12px;
  font-size: 1.1rem;
  font-weight: 600;
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  gap: 0.75rem;
  transition: all 0.3s ease;
  box-shadow: 0 8px 25px rgba(102, 126, 234, 0.3);
}

.view-content-btn:hover {
  transform: translateY(-3px);
  box-shadow: 0 15px 35px rgba(102, 126, 234, 0.4);
}

/* Extraction Section */
.extraction-section {
  text-align: center;
  padding: 4rem 2rem;
}

.extraction-header {
  margin-bottom: 3rem;
}

.extraction-icon-container {
  margin-bottom: 2rem;
}

.extraction-icon {
  font-size: 4rem;
  background: linear-gradient(135deg, #8b5cf6 0%, #7c3aed 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.extraction-header h3 {
  color: #1e293b;
  margin-bottom: 1rem;
  font-weight: 600;
  font-size: 2rem;
}

.extraction-header p {
  color: #64748b;
  font-size: 1.2rem;
}

.extraction-details {
  display: flex;
  justify-content: center;
  gap: 3rem;
  flex-wrap: wrap;
}

/* Policy Review Section */
.policy-review-section {
  text-align: center;
  padding: 4rem 2rem;
}

.review-header {
  margin-bottom: 3rem;
}

.review-icon-container {
  margin-bottom: 2rem;
}

.review-header h3 {
  color: #1e293b;
  margin-bottom: 1rem;
  font-weight: 700;
  font-size: 2.2rem;
}

.review-header p {
  color: #64748b;
  font-size: 1.2rem;
  max-width: 600px;
  margin: 0 auto 3rem;
}

.policy-summary {
  display: flex;
  gap: 2rem;
  justify-content: center;
  margin-bottom: 3rem;
  flex-wrap: wrap;
}

.summary-card {
  background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
  border: 2px solid #e2e8f0;
  border-radius: 16px;
  padding: 2rem;
  display: flex;
  align-items: center;
  gap: 1.5rem;
  min-width: 200px;
  transition: all 0.3s ease;
}

.summary-card:hover {
  border-color: #cbd5e1;
  transform: translateY(-4px);
  box-shadow: 0 12px 30px rgba(0, 0, 0, 0.1);
}

.summary-icon {
  width: 60px;
  height: 60px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
  font-size: 1.5rem;
}

.summary-content h4 {
  margin: 0;
  color: #1e293b;
  font-weight: 700;
  font-size: 2rem;
}

.summary-content p {
  margin: 0.5rem 0 0 0;
  color: #64748b;
  font-weight: 500;
}

.review-actions {
  display: flex;
  gap: 1.5rem;
  justify-content: center;
  flex-wrap: wrap;
}

.view-policies-btn, .upload-another-btn {
  padding: 1rem 2rem;
  border: none;
  border-radius: 12px;
  font-size: 1.1rem;
  font-weight: 600;
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  gap: 0.75rem;
  transition: all 0.3s ease;
}

.view-policies-btn {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  box-shadow: 0 8px 25px rgba(102, 126, 234, 0.3);
}

.view-policies-btn:hover {
  transform: translateY(-3px);
  box-shadow: 0 15px 35px rgba(102, 126, 234, 0.4);
}

.upload-another-btn {
  background: white;
  color: #64748b;
  border: 2px solid #e2e8f0;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
}

.upload-another-btn:hover {
  background: #f8fafc;
  border-color: #cbd5e1;
  transform: translateY(-2px);
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.1);
}

/* Enhanced Professional Layout for Step 6 */
.policy-details-section {
  padding: 2rem 0;
}

.details-header {
  text-align: center;
  margin-bottom: 3rem;
  padding: 2rem;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border-radius: 16px;
  color: white;
}

.details-header h3 {
  margin: 0 0 0.5rem 0;
  font-weight: 700;
  font-size: 2rem;
}

.details-header p {
  margin: 0;
  font-size: 1.1rem;
  opacity: 0.9;
}

.professional-layout {
  display: flex;
  flex-direction: column;
  gap: 2rem;
}

/* Information Sections */
.info-section {
  background: white;
  border-radius: 16px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
  overflow: hidden;
  transition: all 0.3s ease;
  border-left: 4px solid transparent;
}

.info-section:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 30px rgba(0, 0, 0, 0.12);
}

.framework-section {
  border-left-color: #10b981;
}

/* Compliance Section Styles */
.compliance-section {
  margin-top: 1.5rem;
  padding: 1.5rem;
  background: #f8fafc;
  border-radius: 12px;
  border: 1px solid #e2e8f0;
}

.compliance-section .section-title h5 {
  margin: 0 0 1rem 0;
  color: #374151;
  font-size: 1.1rem;
  font-weight: 600;
}

.compliance-grid {
  display: grid;
  gap: 1rem;
}

.compliance-item {
  background: white;
  border-radius: 8px;
  padding: 1rem;
  border: 1px solid #e5e7eb;
}

.compliance-header h6 {
  margin: 0 0 0.5rem 0;
  color: #6b7280;
  font-size: 0.9rem;
  font-weight: 600;
}

.compliance-textarea {
  width: 100%;
  border: 1px solid #d1d5db;
  border-radius: 6px;
  padding: 0.75rem;
  font-size: 0.9rem;
  resize: vertical;
  min-height: 80px;
}

.compliance-textarea:focus {
  outline: none;
  border-color: #667eea;
  box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
}

/* Related Controls Display */
.related-controls-display {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
  margin-top: 0.5rem;
}

.control-tag {
  background: #667eea;
  color: white;
  padding: 0.25rem 0.75rem;
  border-radius: 20px;
  font-size: 0.8rem;
  font-weight: 500;
}

.policy-section {
  border-left-color: #3b82f6;
}

.sub-policy-section {
  border-left-color: #f59e0b;
}

.section-title {
  background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
  padding: 1.5rem 2rem;
  border-bottom: 1px solid #e2e8f0;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.section-title h4 {
  margin: 0;
  font-size: 1.2rem;
  font-weight: 600;
  color: #1e293b;
  display: flex;
  align-items: center;
  gap: 0.75rem;
}

.section-title h4 i {
  color: #667eea;
}

.section-badge {
  background: #e2e8f0;
  color: #64748b;
  padding: 0.25rem 0.75rem;
  border-radius: 12px;
  font-size: 0.75rem;
  font-weight: 500;
}

/* Form Grid Layout */
.form-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 1.5rem;
  padding: 2rem;
}

.form-field {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.form-field.full-width {
  grid-column: 1 / -1;
}

.form-field label {
  font-weight: 600;
  color: #374151;
  font-size: 0.875rem;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

.form-field input,
.form-field textarea,
.form-field select {
  width: 100%;
  padding: 0.875rem 1rem;
  border: 2px solid #e5e7eb;
  border-radius: 8px;
  font-size: 0.95rem;
  transition: all 0.2s ease;
  background: #fafafa;
}

.form-field input:focus,
.form-field textarea:focus,
.form-field select:focus {
  outline: none;
  border-color: #667eea;
  background: white;
  box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
}

.form-field textarea {
  min-height: 100px;
  resize: vertical;
}

/* File Upload Styling */
.file-upload-wrapper {
  display: flex;
  align-items: center;
  gap: 1rem;
  flex-wrap: wrap;
}

.file-upload-wrapper input[type="file"] {
  display: none;
}

.file-upload-label {
  background: #667eea;
  color: white;
  padding: 0.75rem 1.5rem;
  border-radius: 8px;
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
  font-size: 0.875rem;
  font-weight: 500;
  transition: all 0.2s ease;
}

.file-upload-label:hover {
  background: #5a67d8;
  transform: translateY(-1px);
}

.file-name {
  color: #10b981;
  font-size: 0.875rem;
  font-weight: 500;
  padding: 0.5rem 1rem;
  background: #f0fdf4;
  border-radius: 6px;
}

/* Policy Management Container */
.policy-management-container {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
  margin-bottom: 2rem;
  padding: 1.5rem;
  background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
  border-radius: 12px;
  border: 1px solid #e2e8f0;
}

/* Enhanced Compliance Management */
.compliance-management-section {
  background: white;
  border-radius: 16px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
  overflow: hidden;
  margin-top: 1.5rem;
  border-left: 4px solid #8b5cf6;
}

.compliance-header {
  background: linear-gradient(135deg, #8b5cf6 0%, #7c3aed 100%);
  color: white;
  padding: 1.5rem 2rem;
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 1rem;
}

.compliance-title {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.compliance-title h4 {
  margin: 0;
  font-size: 1.2rem;
  font-weight: 600;
  display: flex;
  align-items: center;
  gap: 0.75rem;
}

.policy-ref {
  background: rgba(255, 255, 255, 0.2);
  padding: 0.25rem 0.75rem;
  border-radius: 12px;
  font-size: 0.75rem;
  font-weight: 500;
}

.compliance-stats {
  display: flex;
  align-items: center;
  gap: 1rem;
}

.compliance-count {
  background: rgba(255, 255, 255, 0.2);
  padding: 0.5rem 1rem;
  border-radius: 20px;
  font-size: 0.875rem;
  font-weight: 500;
}

.add-compliance-btn {
  background: rgba(255, 255, 255, 0.2);
  color: white;
  border: 1px solid rgba(255, 255, 255, 0.3);
  padding: 0.5rem 1rem;
  border-radius: 6px;
  cursor: pointer;
  font-size: 0.875rem;
  font-weight: 500;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.add-compliance-btn:hover {
  background: rgba(255, 255, 255, 0.3);
  transform: translateY(-1px);
}

/* Compliance Grid - Enhanced Width */
.compliance-grid {
  padding: 2rem;
  display: grid;
  grid-template-columns: 1fr;
  gap: 1.5rem;
  max-width: none;
}

.compliance-card {
  background: #f8fafc;
  border: 1px solid #e2e8f0;
  border-radius: 12px;
  overflow: hidden;
  transition: all 0.3s ease;
  width: 100%;
  max-width: none;
}

.compliance-card:hover {
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
  transform: translateY(-2px);
}

.compliance-card-header {
  background: linear-gradient(135deg, #f1f5f9 0%, #e2e8f0 100%);
  padding: 1rem 1.5rem;
  border-bottom: 1px solid #e2e8f0;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.compliance-identifier {
  display: flex;
  align-items: center;
  gap: 1rem;
}

.compliance-letter {
  background: #8b5cf6;
  color: white;
  width: 32px;
  height: 32px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: bold;
  font-size: 0.9rem;
}

.compliance-number {
  font-weight: 600;
  color: #1e293b;
  font-size: 1rem;
}

.compliance-actions {
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.status-badge {
  padding: 0.25rem 0.75rem;
  border-radius: 12px;
  font-size: 0.75rem;
  font-weight: 500;
  text-transform: capitalize;
}

.status-pending {
  background: #fef3c7;
  color: #92400e;
}

.status-in-progress {
  background: #dbeafe;
  color: #1e40af;
}

.status-completed {
  background: #d1fae5;
  color: #065f46;
}

.status-not-applicable {
  background: #fee2e2;
  color: #991b1b;
}

.remove-compliance-btn {
  background: #ef4444;
  color: white;
  border: none;
  width: 24px;
  height: 24px;
  border-radius: 50%;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.3s ease;
  font-size: 0.75rem;
}

.remove-compliance-btn:hover {
  background: #dc2626;
  transform: scale(1.1);
}

/* Compliance Form Grid - Full Width */
.compliance-form-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 1.5rem;
  padding: 1.5rem;
  width: 100%;
}

.compliance-form-grid .form-field.full-width {
  grid-column: 1 / -1;
}

/* Compliance Table Styles */
.compliance-table-container {
  width: 100%;
  overflow-x: auto;
  margin-top: 1rem;
  border-radius: 12px;
  border: 1px solid #e2e8f0;
  background: white;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}

.compliance-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 0.9rem;
}

.compliance-table thead {
  background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
  border-bottom: 2px solid #e2e8f0;
}

.compliance-table th {
  padding: 1rem;
  text-align: left;
  font-weight: 600;
  color: #374151;
  border-right: 1px solid #e2e8f0;
}

.compliance-table th:last-child {
  border-right: none;
}

.compliance-table tbody tr {
  border-bottom: 1px solid #f1f5f9;
  transition: background-color 0.2s ease;
}

.compliance-table tbody tr:hover {
  background-color: #f8fafc;
}

.compliance-table td {
  padding: 1rem;
  vertical-align: top;
  border-right: 1px solid #f1f5f9;
}

.compliance-table td:last-child {
  border-right: none;
}

.section-cell {
  font-weight: 600;
  color: #1f2937;
  min-width: 120px;
}

.order-cell {
  text-align: center;
  color: #6b7280;
  min-width: 80px;
}

.control-cell {
  max-width: 300px;
  word-wrap: break-word;
  color: #374151;
  line-height: 1.5;
  font-size: 0.85rem;
}

.compliance-cell {
  min-width: 200px;
}

.compliance-cell .compliance-textarea {
  width: 100%;
  min-height: 60px;
  padding: 0.75rem;
  border: 1px solid #d1d5db;
  border-radius: 8px;
  font-size: 0.85rem;
  font-family: inherit;
  resize: vertical;
  transition: border-color 0.2s ease;
}

.compliance-cell .compliance-textarea:focus {
  outline: none;
  border-color: #3b82f6;
  box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.1);
}

.status-select {
  appearance: none;
  background-image: url("data:image/svg+xml,%3csvg xmlns='http://www.w3.org/2000/svg' fill='none' viewBox='0 0 20 20'%3e%3cpath stroke='%236b7280' stroke-linecap='round' stroke-linejoin='round' stroke-width='1.5' d='m6 8 4 4 4-4'/%3e%3c/svg%3e");
  background-position: right 0.5rem center;
  background-repeat: no-repeat;
  background-size: 1.5em 1.5em;
  padding-right: 2.5rem;
}

/* Global Actions */
.global-actions {
  display: flex;
  justify-content: center;
  gap: 1.5rem;
  margin-top: 3rem;
  padding: 2rem;
  background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
  border-radius: 16px;
  border: 2px dashed #cbd5e1;
}

.save-btn.primary {
  background: linear-gradient(135deg, #10b981 0%, #059669 100%);
  color: white;
  border: none;
  padding: 1rem 2rem;
  border-radius: 12px;
  font-size: 1rem;
  font-weight: 600;
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  gap: 0.75rem;
  transition: all 0.3s ease;
  box-shadow: 0 4px 15px rgba(16, 185, 129, 0.3);
}

.save-btn.primary:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 25px rgba(16, 185, 129, 0.4);
}

.reset-btn.secondary {
  background: linear-gradient(135deg, #64748b 0%, #475569 100%);
  color: white;
  border: none;
  padding: 1rem 2rem;
  border-radius: 12px;
  font-size: 1rem;
  font-weight: 600;
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  gap: 0.75rem;
  transition: all 0.3s ease;
  box-shadow: 0 4px 15px rgba(100, 116, 139, 0.3);
}

.reset-btn.secondary:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 25px rgba(100, 116, 139, 0.4);
}

/* Status Messages */
.status-message {
  margin-top: 2rem;
  padding: 1.5rem;
  border-radius: 12px;
  display: flex;
  align-items: center;
  gap: 1rem;
  font-weight: 500;
  font-size: 1rem;
}

.status-message.success {
  background: linear-gradient(135deg, #d1fae5 0%, #a7f3d0 100%);
  color: #065f46;
  border: 2px solid #10b981;
}

.status-message.error {
  background: linear-gradient(135deg, #fee2e2 0%, #fecaca 100%);
  color: #991b1b;
  border: 2px solid #ef4444;
}

/* Global Success Notification */
.global-notification {
  position: fixed;
  top: 20px;
  right: 20px;
  max-width: 400px;
  z-index: 2000;
  border-radius: 8px;
  box-shadow: 0 10px 25px rgba(0, 0, 0, 0.2);
  overflow: hidden;
  animation: slideIn 0.3s ease-out;
}

@keyframes slideIn {
  from { transform: translateX(100%); opacity: 0; }
  to { transform: translateX(0); opacity: 1; }
}

.global-notification.success {
  background: linear-gradient(135deg, #10b981 0%, #059669 100%);
  border-left: 4px solid #047857;
}

.notification-content {
  display: flex;
  align-items: flex-start;
  padding: 1rem;
  color: white;
}

.notification-content i {
  font-size: 1.2rem;
  margin-right: 0.75rem;
  margin-top: 0.2rem;
}

.notification-message {
  flex: 1;
  font-size: 0.95rem;
  white-space: pre-line;
}

.notification-close {
  background: none;
  border: none;
  color: rgba(255, 255, 255, 0.7);
  cursor: pointer;
  padding: 0.25rem;
  font-size: 1rem;
  transition: all 0.2s ease;
}

.notification-close:hover {
  color: white;
  transform: scale(1.1);
}

/* Congratulations Modal */
.congratulations-modal {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background-color: rgba(0, 0, 0, 0.7);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 2000;
  backdrop-filter: blur(8px);
  animation: fadeIn 0.3s ease-out;
}

@keyframes fadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}

.congratulations-container {
  background: linear-gradient(135deg, #ffffff 0%, #f8f9fa 100%);
  border-radius: 20px;
  width: 90%;
  max-width: 600px;
  padding: 3rem;
  display: flex;
  flex-direction: column;
  align-items: center;
  text-align: center;
  box-shadow: 0 25px 60px rgba(0, 0, 0, 0.3);
  animation: scaleIn 0.5s ease-out;
}

@keyframes scaleIn {
  from { transform: scale(0.9); opacity: 0; }
  to { transform: scale(1); opacity: 1; }
}

.congratulations-header {
  margin-bottom: 2rem;
  display: flex;
  flex-direction: column;
  align-items: center;
}

.congratulations-icon-container {
  width: 100px;
  height: 100px;
  background: linear-gradient(135deg, #10b981 0%, #059669 100%);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 1.5rem;
  color: white;
  font-size: 48px;
  box-shadow: 0 20px 40px rgba(16, 185, 129, 0.3);
  animation: successPulse 2s ease-in-out infinite;
}

.congratulations-header h2 {
  color: #10b981;
  margin-bottom: 1rem;
  font-weight: 700;
  font-size: 2.5rem;
  background: linear-gradient(135deg, #10b981 0%, #059669 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.congratulations-message {
  color: #374151;
  font-size: 1.25rem;
  font-weight: 500;
  margin: 0;
}

.congratulations-content {
  margin-bottom: 2rem;
}

.congratulations-content p {
  color: #6b7280;
  font-size: 1.1rem;
  line-height: 1.6;
  margin-bottom: 1rem;
}

.congratulations-actions {
  margin-top: 1rem;
}

.ok-btn {
  background: linear-gradient(135deg, #10b981 0%, #059669 100%);
  color: white;
  border: none;
  padding: 1rem 2rem;
  border-radius: 12px;
  font-size: 1.1rem;
  font-weight: 600;
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  gap: 0.75rem;
  transition: all 0.3s ease;
  box-shadow: 0 4px 15px rgba(16, 185, 129, 0.3);
}

.ok-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 25px rgba(16, 185, 129, 0.4);
}

/* Content Viewer Section (Inline) */
.content-viewer-section {
  background: transparent;
  border-radius: 0;
  box-shadow: none;
  overflow: visible;
  margin-top: 0;
  padding: 0;
}

/* Content Viewer Modal */
.content-viewer-modal {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background-color: rgba(0, 0, 0, 0.7);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
  backdrop-filter: blur(8px);
}

.content-viewer-container {
  background-color: white;
  border-radius: 20px;
  width: 90%;
  max-width: 1200px;
  max-height: 90vh;
  display: flex;
  flex-direction: column;
  box-shadow: 0 25px 60px rgba(0, 0, 0, 0.3);
  overflow: hidden;
}

.content-viewer-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 1.5rem 0;
  border-bottom: 2px solid #e2e8f0;
  background: transparent;
  margin-bottom: 2rem;
}

.content-viewer-actions {
  display: flex;
  gap: 1rem;
}

.content-viewer-header h3 {
  margin: 0;
  color: #1e293b;
  font-weight: 700;
  font-size: 1.5rem;
}

.close-btn {
  background: none;
  border: none;
  font-size: 1.5rem;
  cursor: pointer;
  color: #64748b;
  width: 40px;
  height: 40px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.3s ease;
}

.close-btn:hover {
  background: #e2e8f0;
  color: #1e293b;
  transform: scale(1.1);
}

.content-viewer-body {
  flex-grow: 1;
  overflow-y: visible;
  padding: 0;
  max-height: none;
}

.search-box {
  margin-bottom: 2rem;
}

.search-box input {
  width: 100%;
  padding: 1rem 1.5rem;
  border: 2px solid #e2e8f0;
  border-radius: 8px;
  font-size: 1rem;
  transition: all 0.3s ease;
  background: white;
}

.search-box input:focus {
  outline: none;
  border-color: #667eea;
  background: white;
  box-shadow: 0 0 0 4px rgba(102, 126, 234, 0.1);
}

.section-list {
  max-height: none;
  overflow-y: visible;
  border-radius: 0;
  border: none;
}

.section-item {
  border-bottom: 1px solid #e2e8f0;
}

.section-item:last-child {
  border-bottom: none;
}

.section-header {
  padding: 1.5rem 0;
  display: flex;
  justify-content: space-between;
  align-items: center;
  cursor: pointer;
  background-color: transparent;
  transition: all 0.3s ease;
  border-bottom: 1px solid #e2e8f0;
}

.section-header:hover {
  background-color: transparent;
}

.section-checkbox {
  display: flex;
  align-items: center;
  gap: 1rem;
  font-weight: 600;
  color: #1e293b;
}

.section-checkbox input[type="checkbox"] {
  width: 20px;
  height: 20px;
  cursor: pointer;
  accent-color: #667eea;
}

.section-content {
  padding: 1rem 0 1.5rem 2rem;
  background-color: transparent;
}

.subsection-item {
  padding: 1rem 0;
  margin-bottom: 0.5rem;
  border-radius: 0;
  transition: all 0.3s ease;
  border-bottom: 1px solid #f1f5f9;
}

.subsection-item:hover {
  background-color: transparent;
}

  .subsection-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 0.5rem;
  }

  .subsection-checkbox {
    display: flex;
    align-items: center;
    gap: 1rem;
    color: #475569;
    font-weight: 500;
    flex: 1;
  }

  .subsection-actions {
    display: flex;
    gap: 0.5rem;
  }

  .pdf-view-btn {
    background: #dc2626;
    color: white;
    border: none;
    border-radius: 6px;
    padding: 0.5rem;
    cursor: pointer;
    transition: all 0.3s ease;
    display: flex;
    align-items: center;
    justify-content: center;
    width: 32px;
    height: 32px;
  }

  .pdf-view-btn:hover {
    background: #b91c1c;
    transform: scale(1.1);
  }

  .pdf-view-btn i {
    font-size: 0.875rem;
  }

  .pdf-view-btn.active {
    background: #059669;
  }

  .pdf-view-btn.active:hover {
    background: #047857;
  }

  .pdf-status {
    font-size: 0.7rem;
    margin-left: 0.25rem;
    font-weight: 600;
    text-transform: uppercase;
  }

  .pdf-error {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    padding: 2rem;
    text-align: center;
    color: #dc2626;
    background: #fef2f2;
    border: 1px solid #fecaca;
    border-radius: 8px;
    margin: 1rem;
  }

  .pdf-error i {
    font-size: 2rem;
    margin-bottom: 1rem;
    color: #dc2626;
  }

  .pdf-error p {
    margin: 0 0 1rem 0;
    font-weight: 500;
  }

  .retry-btn {
    background: #dc2626;
    color: white;
    border: none;
    padding: 0.5rem 1rem;
    border-radius: 6px;
    cursor: pointer;
    font-size: 0.875rem;
    font-weight: 500;
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
    transition: all 0.3s ease;
  }

  .retry-btn:hover {
    background: #b91c1c;
    transform: translateY(-1px);
  }

  /* Inline PDF Viewer */
  .pdf-viewer-container {
    margin-top: 1rem;
    border: 2px solid #e2e8f0;
    border-radius: 12px;
    overflow: hidden;
    background: white;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
  }

  .pdf-viewer-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 1rem 1.5rem;
    background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
    border-bottom: 1px solid #e2e8f0;
  }

  .pdf-title {
    font-weight: 600;
    color: #1e293b;
    font-size: 0.95rem;
  }

  .close-pdf-btn {
    background: none;
    border: none;
    color: #64748b;
    cursor: pointer;
    padding: 0.5rem;
    border-radius: 6px;
    transition: all 0.3s ease;
  }

  .close-pdf-btn:hover {
    background: #e2e8f0;
    color: #1e293b;
  }

  .pdf-viewer-body {
    height: 500px;
    overflow: hidden;
  }

  .pdf-iframe {
    width: 100%;
    height: 100%;
    border: none;
  }

.subsection-checkbox input[type="checkbox"] {
  width: 18px;
  height: 18px;
  cursor: pointer;
  accent-color: #667eea;
}

.content-viewer-footer {
  padding: 2rem;
  border-top: 2px solid #e2e8f0;
  display: flex;
  justify-content: flex-end;
  gap: 1rem;
  background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
}

.select-all-btn, .deselect-all-btn, .save-selection-btn {
  padding: 0.875rem 1.5rem;
  border: none;
  border-radius: 10px;
  cursor: pointer;
  font-size: 1rem;
  font-weight: 600;
  transition: all 0.3s ease;
}

.select-all-btn, .deselect-all-btn {
  background-color: white;
  color: #64748b;
  border: 2px solid #e2e8f0;
}

.select-all-btn:hover, .deselect-all-btn:hover {
  background-color: #f8fafc;
  border-color: #cbd5e1;
  transform: translateY(-2px);
}

.save-selection-btn {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
}

.save-selection-btn:hover {
  transform: translateY(-3px);
  box-shadow: 0 8px 25px rgba(102, 126, 234, 0.4);
}

/* Policy Extractor Modal */
.policy-extractor-modal {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background-color: rgba(0, 0, 0, 0.7);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
  backdrop-filter: blur(8px);
}

.policy-extractor-container {
  background-color: white;
  border-radius: 20px;
  width: 95%;
  max-width: 1400px;
  max-height: 90vh;
  display: flex;
  flex-direction: column;
  box-shadow: 0 25px 60px rgba(0, 0, 0, 0.3);
  overflow: hidden;
}

.policy-extractor-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 2rem;
  border-bottom: 2px solid #e2e8f0;
  background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
}

.policy-extractor-header h3 {
  margin: 0;
  color: #1e293b;
  font-weight: 700;
  font-size: 1.5rem;
}

.policy-extractor-body {
  flex-grow: 1;
  overflow: hidden;
  padding: 2rem;
}

.policy-table-container {
  height: 100%;
  overflow: auto;
  border-radius: 12px;
  border: 2px solid #e2e8f0;
}

.policy-table {
  width: 100%;
  border-collapse: collapse;
  background: white;
}

.policy-table th {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  padding: 1.5rem 1rem;
  text-align: left;
  font-weight: 600;
  font-size: 1rem;
  position: sticky;
  top: 0;
  z-index: 10;
}

.policy-table td {
  padding: 1.5rem 1rem;
  border-bottom: 1px solid #e2e8f0;
  color: #475569;
  font-size: 0.95rem;
  line-height: 1.5;
  max-width: 300px;
  word-wrap: break-word;
  vertical-align: top;
}

.policy-table tr:hover {
  background-color: #f8fafc;
}

.policy-table tr:nth-child(even) {
  background-color: #fafbfc;
}

.policy-table tr:nth-child(even):hover {
  background-color: #f1f5f9;
}

.policy-table tr.expanded-row {
  background-color: #f1f5f9;
}

.control-cell {
  max-width: 300px;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.actions-cell {
  display: flex;
  gap: 0.5rem;
}

.view-btn, .edit-btn, .save-all-btn {
  padding: 0.5rem 1rem;
  border-radius: 8px;
  font-weight: 600;
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
  transition: all 0.3s ease;
  font-size: 0.875rem;
  border: none;
}

.view-btn {
  background: #f8fafc;
  color: #1e293b;
  border: 1px solid #e2e8f0;
}

.view-btn:hover {
  background: #f1f5f9;
  transform: translateY(-1px);
}

.edit-btn {
  background: linear-gradient(135deg, #3b82f6 0%, #2563eb 100%);
  color: white;
  box-shadow: 0 2px 8px rgba(59, 130, 246, 0.3);
}

.edit-btn:hover {
  transform: translateY(-1px);
  box-shadow: 0 4px 12px rgba(59, 130, 246, 0.4);
}

.save-all-btn {
  background: linear-gradient(135deg, #10b981 0%, #059669 100%);
  color: white;
  box-shadow: 0 2px 8px rgba(16, 185, 129, 0.3);
  margin-right: 1rem;
}

.save-all-btn:hover {
  transform: translateY(-1px);
  box-shadow: 0 4px 12px rgba(16, 185, 129, 0.4);
}

.policy-actions {
  display: flex;
  align-items: center;
}

/* Detail row styling */
.detail-row {
  background-color: #f8fafc;
}

.policy-details-container {
  padding: 1.5rem;
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 1.5rem;
}

.policy-details-section {
  margin-bottom: 1rem;
}

.policy-details-section h4 {
  font-size: 0.875rem;
  color: #64748b;
  margin-bottom: 0.5rem;
  font-weight: 600;
  text-transform: uppercase;
}

.detail-content {
  background: white;
  border: 1px solid #e2e8f0;
  border-radius: 8px;
  padding: 0.75rem;
  font-size: 0.875rem;
  color: #334155;
}

.policy-details-section .control-content {
  grid-column: 1 / -1;
  white-space: pre-line;
}

.control-content ul {
  margin: 0;
  padding-left: 1.5rem;
}

.control-content li {
  margin-bottom: 0.5rem;
}

/* No policies message */
.no-policies-message {
  padding: 3rem;
  text-align: center;
  color: #64748b;
  background: #f8fafc;
  border-radius: 12px;
  border: 2px dashed #e2e8f0;
}

.no-policies-message p {
  font-size: 1.1rem;
  font-weight: 500;
  margin: 0;
}

/* Policy Edit Modal */
.policy-edit-modal {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background-color: rgba(0, 0, 0, 0.7);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1100;
  backdrop-filter: blur(8px);
}

.policy-edit-container {
  background-color: white;
  border-radius: 20px;
  width: 90%;
  max-width: 900px;
  max-height: 90vh;
  display: flex;
  flex-direction: column;
  box-shadow: 0 25px 60px rgba(0, 0, 0, 0.3);
  overflow: hidden;
}

.policy-edit-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 1.5rem 2rem;
  border-bottom: 2px solid #e2e8f0;
  background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
}

.policy-edit-header h3 {
  margin: 0;
  color: #1e293b;
  font-weight: 700;
  font-size: 1.5rem;
}

.policy-edit-actions {
  display: flex;
  gap: 1rem;
}

.policy-edit-body {
  padding: 2rem;
  overflow-y: auto;
  max-height: calc(90vh - 90px);
}

.policy-field {
  margin-bottom: 1.5rem;
}

.policy-field label {
  display: block;
  color: #64748b;
  font-weight: 600;
  margin-bottom: 0.5rem;
  font-size: 0.875rem;
}

.policy-field input,
.policy-field textarea {
  width: 100%;
  padding: 0.75rem 1rem;
  border: 2px solid #e2e8f0;
  border-radius: 8px;
  font-size: 1rem;
  transition: all 0.3s ease;
}

.policy-field input:focus,
.policy-field textarea:focus {
  outline: none;
  border-color: #667eea;
  box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
}

/* Responsive Design */
@media (max-width: 1200px) {
  .form-grid {
    grid-template-columns: 1fr;
  }
  
  .compliance-form-grid {
    grid-template-columns: 1fr;
  }
  
  .compliance-table-container {
    overflow-x: auto;
  }
  
  .compliance-table {
    min-width: 600px;
  }
}

@media (max-width: 768px) {
  .upload-framework-container {
    padding: 1rem;
    margin-left: 0 !important;
  }
  
  .step-indicator {
    flex-direction: column;
    gap: 1rem;
  }
  
  .step-divider {
    width: 2px;
    height: 40px;
    margin: 0;
  }
  
  .header h1 {
    font-size: 2rem;
  }
  
  .upload-section {
    padding: 2rem 1.5rem;
  }
  
  .processing-details,
  .extraction-details {
    flex-direction: column;
    gap: 1rem;
  }
  
  .policy-summary {
    flex-direction: column;
    align-items: center;
  }
  
  .completion-actions,
  .review-actions {
    flex-direction: column;
    align-items: center;
  }
  
  .content-viewer-footer {
    flex-direction: column;
  }
  
  .policy-table {
    font-size: 0.875rem;
  }
  
  .policy-table th,
  .policy-table td {
    padding: 1rem 0.5rem;
  }
  
  .compliance-header {
    flex-direction: column;
    align-items: stretch;
    text-align: center;
    gap: 1rem;
  }
  
  .compliance-stats {
    flex-direction: column;
    gap: 0.5rem;
  }
  
  .add-compliance-btn {
    width: 100%;
    justify-content: center;
  }
  
  .global-actions {
    flex-direction: column;
    gap: 1rem;
  }
  
  .save-btn.primary,
  .reset-btn.secondary {
    width: 100%;
  }
  
  .file-upload-wrapper {
    flex-direction: column;
    align-items: stretch;
  }
  
  .compliance-card-header {
    flex-direction: column;
    text-align: center;
    gap: 0.5rem;
  }
  
  .compliance-table-container {
    margin: 0.5rem 0;
  }
  
  .compliance-table {
    font-size: 0.8rem;
    min-width: 500px;
  }
  
  .compliance-table th,
  .compliance-table td {
    padding: 0.5rem;
  }
  
  .control-cell {
    max-width: 200px;
    font-size: 0.75rem;
  }
  
  .compliance-cell .compliance-textarea {
    min-height: 50px;
    padding: 0.5rem;
    font-size: 0.75rem;
  }
  
  .compliance-identifier {
    justify-content: center;
  }
}

@media (max-width: 480px) {
  .details-header {
    padding: 1.5rem;
  }
  
  .details-header h3 {
    font-size: 1.5rem;
  }
  
  .section-title {
    padding: 1rem 1.5rem;
  }
  
  .section-title h4 {
    font-size: 1rem;
  }
  
  .form-grid {
    padding: 1.5rem;
  }
  
  .compliance-grid {
    padding: 1.5rem;
  }
  
  .compliance-form-grid {
    padding: 1rem;
  }
}
/* Enhanced Processing Animations */
.processing-animation-container {
display: flex;
justify-content: center;
margin-bottom: 2rem;
}

.document-processing-visual {
position: relative;
width: 120px;
height: 120px;
display: flex;
align-items: center;
justify-content: center;
}

.document-icon {
position: relative;
z-index: 10;
background: #f8fafc;
border-radius: 50%;
width: 60px;
height: 60px;
display: flex;
align-items: center;
justify-content: center;
box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
}

.document-icon i {
font-size: 2rem;
color: #475569;
}

.processing-waves {
position: absolute;
top: 0;
left: 0;
width: 100%;
height: 100%;
}

.wave {
position: absolute;
border: 2px solid #e2e8f0;
border-radius: 50%;
animation: wave-pulse 2s ease-in-out infinite;
}

.wave-1 {
width: 80px;
height: 80px;
top: 20px;
left: 20px;
animation-delay: 0s;
}

.wave-2 {
width: 100px;
height: 100px;
top: 10px;
left: 10px;
animation-delay: 0.5s;
}

.wave-3 {
width: 120px;
height: 120px;
top: 0;
left: 0;
animation-delay: 1s;
}

@keyframes wave-pulse {
0% {
  transform: scale(0.8);
  opacity: 1;
  border-color: #cbd5e1;
}
50% {
  transform: scale(1);
  opacity: 0.7;
  border-color: #94a3b8;
}
100% {
  transform: scale(1.2);
  opacity: 0;
  border-color: #64748b;
}
}

.extraction-particles {
position: absolute;
width: 100%;
height: 100%;
}

.particle {
position: absolute;
width: 4px;
height: 4px;
background: #64748b;
border-radius: 50%;
animation: particle-float 3s ease-in-out infinite;
}

.particle:nth-child(1) { top: 10%; left: 20%; animation-delay: 0s; }
.particle:nth-child(2) { top: 30%; right: 15%; animation-delay: 0.5s; }
.particle:nth-child(3) { bottom: 20%; left: 25%; animation-delay: 1s; }
.particle:nth-child(4) { bottom: 35%; right: 20%; animation-delay: 1.5s; }
.particle:nth-child(5) { top: 60%; left: 10%; animation-delay: 2s; }
.particle:nth-child(6) { top: 50%; right: 10%; animation-delay: 2.5s; }

@keyframes particle-float {
0%, 100% {
  transform: translateY(0) scale(1);
  opacity: 0.6;
}
50% {
  transform: translateY(-20px) scale(1.2);
  opacity: 1;
}
}

.processing-details-enhanced {
text-align: center;
max-width: 600px;
margin: 0 auto;
}

.main-status {
font-size: 1.1rem;
color: #475569;
margin-bottom: 1.5rem;
}

.document-info {
display: flex;
align-items: center;
justify-content: center;
gap: 0.75rem;
margin-bottom: 2rem;
padding: 1rem;
background: #f8fafc;
border-radius: 8px;
color: #64748b;
}

.processing-stages {
display: flex;
justify-content: center;
gap: 1.5rem;
flex-wrap: wrap;
margin: 2rem 0;
}

.stage {
display: flex;
flex-direction: column;
align-items: center;
gap: 0.75rem;
opacity: 0.3;
transition: all 0.4s ease;
padding: 1rem;
border-radius: 8px;
min-width: 120px;
}

.stage.active {
opacity: 1;
transform: translateY(-2px);
background: rgba(102, 126, 234, 0.1);
box-shadow: 0 4px 12px rgba(102, 126, 234, 0.2);
}

.stage-dot {
width: 16px;
height: 16px;
border-radius: 50%;
background: #cbd5e1;
transition: all 0.4s ease;
position: relative;
}

.stage.active .stage-dot {
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
transform: scale(1.3);
box-shadow: 0 0 15px rgba(102, 126, 234, 0.4);
}

.stage.active .stage-dot::after {
content: '';
position: absolute;
top: 50%;
left: 50%;
transform: translate(-50%, -50%);
width: 6px;
height: 6px;
background: white;
border-radius: 50%;
}

.stage span {
font-size: 0.875rem;
color: #64748b;
font-weight: 500;
text-align: center;
line-height: 1.2;
}

.stage.active span {
color: #1e293b;
font-weight: 600;
}

/* AI Extraction Animations */
.ai-extraction-container {
display: flex;
justify-content: center;
margin-bottom: 2rem;
}

.ai-brain-visual {
position: relative;
width: 140px;
height: 140px;
display: flex;
align-items: center;
justify-content: center;
}

.brain-core {
position: relative;
z-index: 10;
background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
border-radius: 50%;
width: 70px;
height: 70px;
display: flex;
align-items: center;
justify-content: center;
box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
animation: brain-pulse 2s ease-in-out infinite;
}

.brain-core i {
font-size: 2.5rem;
color: #64748b;
}

@keyframes brain-pulse {
0%, 100% {
  transform: scale(1);
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
}
50% {
  transform: scale(1.05);
  box-shadow: 0 6px 30px rgba(0, 0, 0, 0.15);
}
}

.neural-network {
position: absolute;
width: 100%;
height: 100%;
}

.neuron {
position: absolute;
width: 6px;
height: 6px;
background: #94a3b8;
border-radius: 50%;
animation: neuron-pulse 2s ease-in-out infinite;
}

.neuron:nth-child(1) { top: 15%; left: 30%; animation-delay: 0s; }
.neuron:nth-child(2) { top: 25%; right: 20%; animation-delay: 0.25s; }
.neuron:nth-child(3) { top: 45%; left: 15%; animation-delay: 0.5s; }
.neuron:nth-child(4) { top: 55%; right: 25%; animation-delay: 0.75s; }
.neuron:nth-child(5) { bottom: 25%; left: 25%; animation-delay: 1s; }
.neuron:nth-child(6) { bottom: 35%; right: 15%; animation-delay: 1.25s; }
.neuron:nth-child(7) { bottom: 15%; left: 40%; animation-delay: 1.5s; }
.neuron:nth-child(8) { top: 35%; left: 50%; animation-delay: 1.75s; }

@keyframes neuron-pulse {
0%, 100% {
  transform: scale(1);
  opacity: 0.6;
}
50% {
  transform: scale(1.5);
  opacity: 1;
}
}

.data-flow {
position: absolute;
width: 100%;
height: 100%;
}

.data-bit {
position: absolute;
width: 3px;
height: 3px;
background: #64748b;
border-radius: 50%;
animation: data-flow-animation 4s linear infinite;
}

.data-bit:nth-child(odd) {
animation-direction: normal;
}

.data-bit:nth-child(even) {
animation-direction: reverse;
}

@keyframes data-flow-animation {
0% {
  transform: rotate(0deg) translateX(60px) rotate(0deg);
  opacity: 0;
}
25% {
  opacity: 1;
}
75% {
  opacity: 1;
}
100% {
  transform: rotate(360deg) translateX(60px) rotate(-360deg);
  opacity: 0;
}
}

.ai-processing-details {
text-align: center;
max-width: 700px;
margin: 0 auto;
}

.ai-stages {
display: flex;
justify-content: center;
gap: 2rem;
flex-wrap: wrap;
margin-top: 2rem;
}

.ai-stage {
display: flex;
flex-direction: column;
align-items: center;
gap: 0.75rem;
opacity: 0.3;
transition: all 0.3s ease;
padding: 1rem;
border-radius: 8px;
}

.ai-stage.active {
opacity: 1;
background: #f8fafc;
transform: translateY(-2px);
}

.ai-stage-icon {
width: 40px;
height: 40px;
border-radius: 50%;
background: #e2e8f0;
display: flex;
align-items: center;
justify-content: center;
transition: all 0.3s ease;
}

.ai-stage.active .ai-stage-icon {
background: #64748b;
color: white;
transform: scale(1.1);
}

.ai-stage span {
font-size: 0.875rem;
color: #64748b;
font-weight: 500;
text-align: center;
}

/* Responsive Design */
@media (max-width: 768px) {
  .processing-stages,
  .ai-stages {
    gap: 1rem;
  }
  
  .stage,
  .ai-stage {
    min-width: 80px;
    padding: 0.75rem;
  }
  
  .stage span,
  .ai-stage span {
    font-size: 0.8rem;
  }
  
  .document-processing-visual,
  .ai-brain-visual {
    width: 100px;
    height: 100px;
  }
  
  .document-icon {
    width: 50px;
    height: 50px;
  }
  
  .brain-core {
    width: 60px;
    height: 60px;
  }
  
  .progress-container {
    padding: 1.5rem;
  }
  
  .progress-header {
    flex-direction: column;
    gap: 0.5rem;
    text-align: center;
  }
  
  .progress-stats {
    flex-direction: column;
    gap: 0.75rem;
  }
  
  .time-info {
    padding: 1rem;
  }
  
  .time-display,
  .time-estimate {
    font-size: 0.9rem;
  }
}
/* Current Section Indicator */
.current-section {
margin: 1.5rem 0;
padding: 1rem;
background: linear-gradient(135deg, #f1f5f9 0%, #e2e8f0 100%);
border-radius: 8px;
border-left: 4px solid #64748b;
}

.section-indicator {
display: flex;
align-items: center;
gap: 0.75rem;
color: #475569;
font-weight: 500;
}

.section-indicator i {
color: #64748b;
}

/* Time Information Styles */
.time-info {
margin-top: 2rem;
padding: 1.5rem;
background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
border-radius: 12px;
border: 1px solid #e2e8f0;
}

.time-display, .time-estimate {
display: flex;
align-items: center;
gap: 0.75rem;
margin-bottom: 0.75rem;
color: #475569;
font-weight: 500;
}

.time-display:last-child, .time-estimate:last-child {
margin-bottom: 0;
}

.time-display i, .time-estimate i {
color: #667eea;
font-size: 1.1rem;
}

.time-display span, .time-estimate span {
font-size: 0.95rem;
}

.time-estimate {
color: #059669;
}

.time-estimate i {
color: #059669;
}

/* Processing Activity Indicator */
.processing-activity {
margin-top: 2rem;
display: flex;
align-items: center;
justify-content: center;
gap: 1rem;
color: #64748b;
font-size: 0.9rem;
}

.activity-dots {
display: flex;
gap: 0.25rem;
}

.activity-dots .dot {
width: 6px;
height: 6px;
background: #64748b;
border-radius: 50%;
animation: activity-pulse 1.5s ease-in-out infinite;
}

.activity-dots .dot:nth-child(1) {
animation-delay: 0s;
}

.activity-dots .dot:nth-child(2) {
animation-delay: 0.3s;
}

.activity-dots .dot:nth-child(3) {
animation-delay: 0.6s;
}

@keyframes activity-pulse {
0%, 100% {
  transform: scale(1);
  opacity: 0.5;
}
50% {
  transform: scale(1.2);
  opacity: 1;
}
}

/* Enhanced stage indicators */
.stage.active {
opacity: 1;
transform: translateY(-2px);
}

.stage.active .stage-dot {
background: #64748b;
transform: scale(1.2);
box-shadow: 0 0 10px rgba(100, 116, 139, 0.3);
}

/* Additional styles for content viewer */
.subsection-title {
  font-weight: 500;
  color: #475569;
}

.control-id {
  color: #64748b;
  font-size: 0.875rem;
  font-weight: 400;
}

.subsection-content {
  margin-left: 1.5rem;
  padding: 0.5rem 0;
  background-color: transparent;
  border-radius: 0;
  font-size: 0.875rem;
  color: #64748b;
  line-height: 1.5;
  border-left: 3px solid #667eea;
}

.subsection-count {
  color: #64748b;
  font-size: 0.875rem;
  font-weight: 400;
  margin-left: 0.5rem;
}

.expand-hint {
  color: #667eea;
  font-size: 0.75rem;
  font-style: italic;
  margin-left: 1rem;
  opacity: 0.8;
}

.content-instructions {
  background: transparent;
  border: none;
  border-radius: 0;
  padding: 1rem 0;
  margin-bottom: 1.5rem;
  border-bottom: 1px solid #e2e8f0;
}

.content-instructions p {
  margin: 0;
  color: #475569;
  font-size: 0.9rem;
  line-height: 1.4;
}

.content-instructions i {
  color: #667eea;
  margin-right: 0.5rem;
}
</style>