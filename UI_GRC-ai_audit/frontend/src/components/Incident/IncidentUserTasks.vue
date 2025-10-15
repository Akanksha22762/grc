<template>
  <div class="incident-tasks-page">
    <div class="incident-content">
      <h1 class="incident-title">Incident Task Management</h1>

      <!-- User Filter -->
      <div class="user-filter-section">
        <CustomDropdown 
          v-model="selectedUserId"
          :config="userFilterConfig"
          @change="fetchData"
        />
      </div>

      <!-- Task Type Tabs -->
      <div class="task-type-tabs">
        <button 
          :class="['task-type-button', { active: activeTab === 'user' }]" 
          @click="activeTab = 'user'"
        >
          My Tasks
          <span class="task-count">{{ userIncidents.length }}</span>
        </button>
        <button 
          :class="['task-type-button', { active: activeTab === 'reviewer' }]" 
          @click="switchToReviewerTab"
        >
          Reviewer Tasks
          <span class="task-count">{{ reviewerTasks.length }}</span>
        </button>
      </div>

      <!-- Loading and Error States -->
      <div v-if="loading" class="loading-state">
        <div class="spinner"></div>
        <span>Loading data...</span>
      </div>
      
      <div v-else-if="error" class="error-state">
        {{ error }}
      </div>

      <!-- User Tasks View -->
      <div v-else-if="activeTab === 'user' && !showMitigationWorkflow && !showReviewerWorkflow">
        <div v-if="!selectedUserId" class="no-data-state">
          <p>Please select a user to view their assigned tasks.</p>
        </div>
        <div v-else-if="userIncidents.length === 0" class="no-data-state">
          <p>No tasks assigned to this user.</p>
        </div>
        <div v-else>
          <CollapsibleTable
            v-for="section in userTaskSections"
            :key="section.name"
            :section-config="section"
            :table-headers="userTaskTableHeaders"
            :is-expanded="expandedSections[section.statusKey]"
            @toggle="toggleSection(section.statusKey)"
            @taskClick="handleUserTaskClick"
          />
        </div>
      </div>

      <!-- Reviewer Tasks View -->
      <div v-else-if="activeTab === 'reviewer' && !showMitigationWorkflow && !showReviewerWorkflow">
        <div v-if="!selectedUserId" class="no-data-state">
          <p>Please select a user to view their reviewer tasks.</p>
        </div>
        <div v-else-if="reviewerTasks.length === 0" class="no-data-state">
          <p>No review tasks assigned to this user.</p>
        </div>
        <div v-else>
          <CollapsibleTable
            v-for="section in reviewerTaskSections"
            :key="section.name"
            :section-config="section"
            :table-headers="reviewerTaskTableHeaders"
            :is-expanded="expandedSections[section.statusKey]"
            @toggle="toggleSection(section.statusKey)"
            @taskClick="handleReviewerTaskClick"
          />
        </div>
      </div>
    </div>

    <!-- Incident Mitigation Workflow -->
    <div v-if="showMitigationWorkflow" class="workflow-overlay">
      <div class="workflow-container">
        <!-- Back Button -->
        <div class="workflow-header">
          <button @click="closeMitigationModal" class="back-button">
            <i class="fas fa-arrow-left"></i>
            Back to Tasks
          </button>
          <h2>{{ isAuditFinding ? 'Audit Finding' : 'Incident' }} Mitigation Workflow</h2>
        </div>

        <!-- Rejection Banner -->
        <div v-if="isIncidentRejected" class="rejection-banner">
          <div class="rejection-content">
            <div class="rejection-icon">⚠️</div>
            <div class="rejection-text">
              <h3>This incident has been rejected and requires resubmission</h3>
              <p>The reviewer has rejected your submission. Please review the feedback below, update the required information, and resubmit for review.</p>
            </div>
          </div>
        </div>

        <!-- Loading State -->
        <div v-if="loadingMitigations" class="loading-state">
          <div class="spinner"></div>
          <span>Loading mitigation steps...</span>
        </div>

        <!-- No Data State -->
        <div v-else-if="!mitigationSteps.length" class="no-data-state">
          No mitigation steps found for this incident.
        </div>

        <!-- Workflow Steps -->
        <div v-else class="workflow-steps">
          <!-- Horizontal Steps Navigation -->
          <div class="steps-navigation">
            <button 
              v-for="(step, index) in mitigationSteps" 
              :key="index"
              :class="['step-button', { 
                active: currentStep === index,
                completed: step.status === 'Completed',
                approved: step.approved === true,
                rejected: step.approved === false
              }]"
              @click="currentStep = index"
            >
              <span class="step-number">{{ index + 1 }}</span>
              <span class="step-title">{{ step.description }}</span>
              <span v-if="step.status === 'Completed'" class="step-status">
                <i class="fas fa-check"></i>
              </span>
            </button>
            
            <!-- Questionnaire Step -->
            <button 
              v-if="allStepsCompleted"
              :class="['step-button', { active: currentStep === mitigationSteps.length }]"
              @click="currentStep = mitigationSteps.length"
            >
              <span class="step-number">{{ mitigationSteps.length + 1 }}</span>
              <span class="step-title">Assessment Questionnaire</span>
            </button>
          </div>

          <!-- Step Content -->
          <div class="step-content">
            <!-- Mitigation Step Content -->
            <div v-if="currentStep < mitigationSteps.length" class="mitigation-step-content">
              <div class="step-header">
                <h3>Step {{ currentStep + 1 }}: {{ mitigationSteps[currentStep].description }}</h3>
                <div class="step-status-indicator">
                  <span v-if="mitigationSteps[currentStep].approved === true" class="status-approved">
                    <i class="fas fa-check-circle"></i> Approved
                  </span>
                  <span v-else-if="mitigationSteps[currentStep].approved === false" class="status-rejected">
                    <i class="fas fa-times-circle"></i> Rejected
                  </span>
                  <span v-else-if="mitigationSteps[currentStep].status === 'Completed'" class="status-pending">
                    <i class="fas fa-clock"></i> Pending Review
                  </span>
                  <span v-else class="status-not-started">
                    <i class="fas fa-circle"></i> Not Started
                  </span>
                </div>
              </div>

              <!-- Approval Status Display -->
              <div v-if="mitigationSteps[currentStep].approved === true" class="approval-status">
                <div class="approval-message">
                  <i class="fas fa-lock"></i>
                  This step has been approved by the reviewer and is locked for editing
                </div>
                <div v-if="mitigationSteps[currentStep].comments" class="comments-display">
                  <h4>Comments</h4>
                  <p>{{ mitigationSteps[currentStep].comments }}</p>
                </div>
                <div v-if="mitigationSteps[currentStep].fileName" class="file-display">
                  <h4>Evidence</h4>
                  <a :href="mitigationSteps[currentStep]['aws-file_link']" :download="mitigationSteps[currentStep].fileName" target="_blank">
                    <i class="fas fa-download"></i> {{ mitigationSteps[currentStep].fileName }}
                  </a>
                </div>
              </div>

              <!-- Rejection Status Display -->
              <div v-else-if="mitigationSteps[currentStep].approved === false" class="rejection-status">
                <div class="rejection-message">
                  <i class="fas fa-exclamation-triangle"></i>
                  This step was rejected by the reviewer and needs to be updated
                </div>
                <div v-if="mitigationSteps[currentStep].remarks" class="rejection-feedback">
                  <h4>Reviewer Feedback</h4>
                  <p>{{ mitigationSteps[currentStep].remarks }}</p>
                </div>
              </div>

              <!-- Step Input Form -->
              <div v-if="mitigationSteps[currentStep].approved === false || mitigationSteps[currentStep].approved === null" class="step-form">
                <!-- Previous Comments -->
                <div v-if="mitigationSteps[currentStep].previousComments && mitigationSteps[currentStep].previousComments.trim()" class="previous-comments">
                  <h4>Previous Comments</h4>
                  <div class="previous-comments-content">
                    {{ mitigationSteps[currentStep].previousComments }}
                  </div>
                </div>

                <!-- Comments Input -->
                <div class="form-group">
                  <label for="comments">
                    {{ mitigationSteps[currentStep].previousComments && mitigationSteps[currentStep].previousComments.trim() ? 'Add New Comments:' : 'Comments:' }}
                  </label>
                  <textarea 
                    id="comments" 
                    v-model="mitigationSteps[currentStep].comments" 
                    :placeholder="mitigationSteps[currentStep].previousComments && mitigationSteps[currentStep].previousComments.trim() ? 'Add additional comments about this mitigation step...' : 'Add your comments about this mitigation step...'"
                    rows="4"
                  ></textarea>
                </div>

                <!-- File Upload -->
                <div class="form-group">
                  <label>Evidence</label>
                  <div class="file-upload-section">
                    <label class="file-upload-button">
                      <i class="fas fa-upload"></i> Upload Evidence
                      <input type="file" @change="handleFileUpload($event, currentStep)" accept=".pdf,.doc,.docx,.jpg,.png">
                    </label>
                    <div v-if="mitigationSteps[currentStep].uploading" class="upload-status">
                      <i class="fas fa-spinner fa-spin"></i> Uploading...
                    </div>
                    <div v-else-if="mitigationSteps[currentStep].fileName" class="file-info">
                      <i class="fas fa-file"></i> {{ mitigationSteps[currentStep].fileName }}
                    </div>
                  </div>
                </div>

                <!-- Complete Button -->
                <div class="form-actions">
                  <button 
                    @click="updateStepStatus(currentStep, 'Completed')" 
                    class="complete-button"
                    :class="{ active: mitigationSteps[currentStep].status === 'Completed' }"
                  >
                    <i class="fas fa-check"></i> Mark as Complete
                  </button>
                </div>
              </div>
            </div>

            <!-- Questionnaire Content -->
            <div v-else-if="currentStep === mitigationSteps.length && allStepsCompleted" class="questionnaire-content">
              <div class="questionnaire-header">
                <h3>Incident Assessment Questionnaire</h3>
                <p>Please complete the assessment questionnaire to finalize your submission.</p>
              </div>

              <div class="questionnaire-form">
                <!-- Question 1: Cost -->
                <div class="question-group">
                  <label class="question-label">
                    <span class="question-number">1</span>
                    What is the total cost for implementing this mitigation? (Optional)
                  </label>
                  <div class="input-with-prefix">
                    <span class="currency-prefix">$</span>
                    <input 
                      type="number" 
                      v-model="questionnaireData.cost" 
                      placeholder="Enter amount (e.g., 5000.50)"
                      class="question-input currency-input"
                      min="0"
                      step="0.01"
                      @input="validateCurrencyInput('cost', $event)"
                    />
                  </div>
                  <small class="field-hint">Include labor, materials, technology, and any third-party costs</small>
                </div>

                <!-- Question 2: Impact -->
                <div class="question-group">
                  <label class="question-label">
                    <span class="question-number">2</span>
                    What is the overall impact level of this incident? (Optional)
                  </label>
                  <select v-model="questionnaireData.impact" class="question-select">
                    <option value="">Select impact level...</option>
                    <option value="Very Low">Very Low - Minimal disruption, easily contained</option>
                    <option value="Low">Low - Minor disruption, limited scope</option>
                    <option value="Medium">Medium - Moderate disruption, manageable impact</option>
                    <option value="High">High - Significant disruption, widespread impact</option>
                    <option value="Very High">Very High - Severe disruption, critical impact</option>
                  </select>
                  <small class="field-hint">Consider operational, business, and stakeholder impact</small>
                </div>

                <!-- Question 3: Financial Impact -->
                <div class="question-group">
                  <label class="question-label">
                    <span class="question-number">3</span>
                    What is the financial impact scale of this incident? (Optional)
                  </label>
                  <select v-model="questionnaireData.financialImpact" class="question-select">
                    <option value="">Select financial impact level...</option>
                    <option value="Very Low">Very Low - Under $1,000 in losses/costs</option>
                    <option value="Low">Low - $1,000 - $10,000 in losses/costs</option>
                    <option value="Medium">Medium - $10,000 - $100,000 in losses/costs</option>
                    <option value="High">High - $100,000 - $1,000,000 in losses/costs</option>
                    <option value="Very High">Very High - Over $1,000,000 in losses/costs</option>
                  </select>
                  <small class="field-hint">Include direct losses, opportunity costs, and recovery expenses</small>
                </div>

                <!-- Question 4: Reputational Impact -->
                <div class="question-group">
                  <label class="question-label">
                    <span class="question-number">4</span>
                    What is the reputational impact scale of this incident? (Optional)
                  </label>
                  <select v-model="questionnaireData.reputationalImpact" class="question-select">
                    <option value="">Select reputational impact level...</option>
                    <option value="Very Low">Very Low - Minimal or no reputational damage</option>
                    <option value="Low">Low - Minor reputational concerns, limited visibility</option>
                    <option value="Medium">Medium - Moderate reputational impact, some stakeholder concern</option>
                    <option value="High">High - Significant reputational damage, widespread attention</option>
                    <option value="Very High">Very High - Severe reputational crisis, major media coverage</option>
                  </select>
                  <small class="field-hint">Consider impact on brand, customer trust, media coverage, and stakeholder confidence</small>
                </div>

                <!-- Question 5: Operational Impact -->
                <div class="question-group">
                  <label class="question-label">
                    <span class="question-number">5</span>
                    What is the operational impact scale of this incident? (Optional)
                  </label>
                  <select v-model="questionnaireData.operationalImpact" class="question-select">
                    <option value="">Select operational impact level...</option>
                    <option value="Very Low">Very Low - Minimal disruption, normal operations maintained</option>
                    <option value="Low">Low - Minor disruption, limited service impact</option>
                    <option value="Medium">Medium - Moderate disruption, some services affected</option>
                    <option value="High">High - Significant disruption, major service interruption</option>
                    <option value="Very High">Very High - Severe disruption, critical systems down</option>
                  </select>
                  <small class="field-hint">Consider disruptions to processes, services, productivity, and normal operations</small>
                </div>

                <!-- Question 6: Financial Loss -->
                <div class="question-group">
                  <label class="question-label">
                    <span class="question-number">6</span>
                    What is the estimated financial loss from this incident? (Optional)
                  </label>
                  <div class="input-with-prefix">
                    <span class="currency-prefix">$</span>
                    <input 
                      type="number" 
                      v-model="questionnaireData.financialLoss" 
                      placeholder="Enter total loss amount (e.g., 25000.00)"
                      class="question-input currency-input"
                      min="0"
                      step="0.01"
                      @input="validateCurrencyInput('financialLoss', $event)"
                    />
                  </div>
                  <small class="field-hint">Include revenue loss, regulatory fines, penalties, legal costs, and recovery expenses</small>
                </div>

                <!-- Question 7: System Downtime -->
                <div class="question-group">
                  <label class="question-label">
                    <span class="question-number">7</span>
                    What is the expected system downtime if this incident occurs again? (Optional)
                  </label>
                  <div class="input-with-suffix">
                    <input 
                      type="number" 
                      v-model="questionnaireData.systemDowntime" 
                      placeholder="Enter hours (e.g., 8.5)"
                      class="question-input hours-input"
                      min="0"
                      step="0.5"
                      @input="validateHoursInput('systemDowntime', $event)"
                    />
                    <span class="hours-suffix">hours</span>
                  </div>
                  <small class="field-hint">Estimate total time systems/services would be unavailable (decimals allowed, e.g., 2.5 hours)</small>
                </div>

                <!-- Question 8: Recovery Time -->
                <div class="question-group">
                  <label class="question-label">
                    <span class="question-number">8</span>
                    How long did it take to recover from this incident? (Optional)
                  </label>
                  <div class="input-with-suffix">
                    <input 
                      type="number" 
                      v-model="questionnaireData.recoveryTime" 
                      placeholder="Enter hours (e.g., 12.0)"
                      class="question-input hours-input"
                      min="0"
                      step="0.5"
                      @input="validateHoursInput('recoveryTime', $event)"
                    />
                    <span class="hours-suffix">hours</span>
                  </div>
                  <small class="field-hint">Time from incident detection to complete restoration of normal operations (decimals allowed)</small>
                </div>

                <!-- Question 9: Risk Recurrence -->
                <div class="question-group">
                  <label class="question-label">
                    <span class="question-number">9</span>
                    Is it possible that this incident will recur again? (Optional)
                  </label>
                  <select v-model="questionnaireData.riskRecurrence" class="question-select">
                    <option value="">Select likelihood...</option>
                    <option value="yes">Yes - High likelihood of recurrence</option>
                    <option value="maybe">Maybe - Possible but uncertain recurrence</option>
                    <option value="no">No - Very unlikely to recur</option>
                  </select>
                  <small class="field-hint">Consider if root causes have been addressed and preventive measures are in place</small>
                </div>

                <!-- Question 10: Improvement Initiative -->
                <div class="question-group">
                  <label class="question-label">
                    <span class="question-number">10</span>
                    Is this mitigation an improvement initiative that will prevent future recurrence? (Optional)
                  </label>
                  <select v-model="questionnaireData.improvementInitiative" class="question-select">
                    <option value="">Select prevention level...</option>
                    <option value="yes">Yes - Completely prevents recurrence</option>
                    <option value="partially">Partially - Reduces likelihood of recurrence</option>
                    <option value="no">No - Does not prevent recurrence</option>
                  </select>
                  <small class="field-hint">Assess whether this mitigation addresses root causes and prevents similar incidents</small>
                </div>
              </div>

              <div class="questionnaire-actions">
                <button @click="closeMitigationModal" class="cancel-button">
                  <i class="fas fa-times"></i> Cancel
                </button>
                <button 
                  @click="submitIncidentAssessment" 
                  class="submit-button"
                  :disabled="!isQuestionnaireValid"
                >
                  <i class="fas fa-check-circle"></i> Submit Assessment
                </button>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Reviewer Workflow -->
    <div v-if="showReviewerWorkflow" class="workflow-overlay">
      <div class="workflow-container">
        <!-- Back Button -->
        <div class="workflow-header">
          <button @click="closeReviewerModal" class="back-button">
            <i class="fas fa-arrow-left"></i>
            Back to Tasks
          </button>
          <h2>Review Incident Mitigations</h2>
        </div>

        <!-- Loading State -->
        <div v-if="loadingMitigations" class="loading-state">
          <div class="spinner"></div>
          <span>Loading mitigation data...</span>
        </div>

        <!-- Reviewer Content -->
        <div v-else class="reviewer-content">
          <div class="incident-summary">
            <h3>{{ currentReviewTask?.Title || 'Incident #' + currentReviewTask?.id }}</h3>
            <p><strong>ID:</strong> {{ currentReviewTask?.id }}</p>
            <p><strong>Submitted By:</strong> {{ getUserName(currentReviewTask?.AssignerId) }}</p>
          </div>

          <!-- Questionnaire Review -->
          <div v-if="questionnaireReviewData" class="questionnaire-review">
            <h3>Assessment Questionnaire</h3>
            <div class="questionnaire-grid">
              <div class="questionnaire-item" v-if="questionnaireReviewData.cost">
                <label>Cost for Mitigation:</label>
                <p>{{ questionnaireReviewData.cost }}</p>
              </div>
              
              <div class="questionnaire-item" v-if="questionnaireReviewData.impact">
                <label>Impact:</label>
                <p>{{ questionnaireReviewData.impact }}</p>
              </div>
              
              <div class="questionnaire-item" v-if="questionnaireReviewData.financialImpact">
                <label>Financial Impact:</label>
                <p>{{ questionnaireReviewData.financialImpact }}</p>
              </div>
              
              <div class="questionnaire-item" v-if="questionnaireReviewData.reputationalImpact">
                <label>Reputational Impact Scale:</label>
                <p>{{ questionnaireReviewData.reputationalImpact }}</p>
              </div>
              
              <div class="questionnaire-item" v-if="questionnaireReviewData.operationalImpact">
                <label>Operational Impact Scale:</label>
                <p>{{ questionnaireReviewData.operationalImpact }}</p>
              </div>
              
              <div class="questionnaire-item" v-if="questionnaireReviewData.financialLoss">
                <label>Financial Loss:</label>
                <p>{{ questionnaireReviewData.financialLoss }}</p>
              </div>
              
              <div class="questionnaire-item" v-if="questionnaireReviewData.systemDowntime">
                <label>Expected System Downtime (hrs):</label>
                <p>{{ questionnaireReviewData.systemDowntime }}</p>
              </div>
              
              <div class="questionnaire-item" v-if="questionnaireReviewData.recoveryTime">
                <label>Recovery Time (hrs):</label>
                <p>{{ questionnaireReviewData.recoveryTime }}</p>
              </div>
              
              <div class="questionnaire-item" v-if="questionnaireReviewData.riskRecurrence">
                <label>Risk Recurrence Possibility:</label>
                <p>{{ questionnaireReviewData.riskRecurrence }}</p>
              </div>
              
              <div class="questionnaire-item" v-if="questionnaireReviewData.improvementInitiative">
                <label>Improvement Initiative:</label>
                <p>{{ questionnaireReviewData.improvementInitiative }}</p>
              </div>
              
              <div class="questionnaire-item" v-if="questionnaireReviewData.submittedAt">
                <label>Submitted At:</label>
                <p>{{ formatDateTime(questionnaireReviewData.submittedAt) }}</p>
              </div>
            </div>

            <!-- Assessment Approval -->
            <div v-if="!reviewCompleted" class="assessment-approval">
              <h4>Assessment Review</h4>
              <div class="approval-controls">
                <button 
                  @click="approveAssessment(true)" 
                  class="approve-button"
                  :class="{ active: assessmentFeedback.approved === true }"
                >
                  <i class="fas fa-check-circle"></i> Approve Assessment
                </button>
                <button 
                  @click="approveAssessment(false)" 
                  class="reject-button"
                  :class="{ active: assessmentFeedback.approved === false }"
                >
                  <i class="fas fa-times-circle"></i> Reject Assessment
                </button>
              </div>
              
              <div v-if="assessmentFeedback.approved === false" class="feedback-section">
                <label for="assessment-feedback">Assessment Feedback (required for rejection):</label>
                <textarea 
                  id="assessment-feedback"
                  v-model="assessmentFeedback.remarks" 
                  placeholder="Provide detailed feedback about why the assessment was rejected..."
                  rows="4"
                ></textarea>
              </div>
            </div>
          </div>

          <!-- Mitigation Review -->
          <div class="mitigation-review">
            <h3>Mitigation Review</h3>
            <div class="mitigation-list">
              <div 
                v-for="(mitigation, id) in mitigationReviewData" 
                :key="id" 
                class="mitigation-item"
              >
                <div class="mitigation-header">
                  <h4>Mitigation #{{ id }}</h4>
                  <div class="mitigation-status" :class="{ 
                    approved: mitigation.approved === true, 
                    rejected: mitigation.approved === false,
                    pending: mitigation.approved === undefined
                  }">
                    <i class="fas" :class="{
                      'fa-check-circle': mitigation.approved === true,
                      'fa-times-circle': mitigation.approved === false,
                      'fa-clock': mitigation.approved === undefined
                    }"></i>
                    {{ mitigation.approved === true ? 'Approved' : 
                       mitigation.approved === false ? 'Rejected' : 'Pending Review' }}
                  </div>
                </div>
                
                <div class="mitigation-content">
                  <div class="mitigation-description">
                    <h5>Description</h5>
                    <p>{{ mitigation.description }}</p>
                  </div>
                  
                  <div v-if="mitigation.comments" class="mitigation-comments">
                    <h5>User Comments</h5>
                    <p>{{ mitigation.comments }}</p>
                  </div>
                  
                  <div v-if="mitigation['aws-file_link']" class="mitigation-evidence">
                    <h5>Evidence</h5>
                    <a :href="mitigation['aws-file_link']" download :filename="mitigation.fileName" class="evidence-link">
                      <i class="fas fa-download"></i> {{ mitigation.fileName }}
                    </a>
                  </div>
                </div>
                
                <div class="mitigation-actions">
                  <div v-if="mitigation.approved !== true && mitigation.approved !== false && !reviewCompleted" class="approval-buttons">
                    <button @click="approveMitigation(id, true)" class="approve-button">
                      <i class="fas fa-check-double"></i> Approve
                    </button>
                    <button @click="approveMitigation(id, false)" class="reject-button">
                      <i class="fas fa-ban"></i> Reject
                    </button>
                  </div>
                  
                  <div v-if="mitigation.approved === false && !reviewCompleted" class="feedback-section">
                    <label for="remarks">Feedback (required for rejection):</label>
                    <textarea 
                      id="remarks" 
                      v-model="mitigation.remarks" 
                      placeholder="Provide feedback explaining why this mitigation was rejected..."
                    ></textarea>
                    <button @click="updateRemarks(id)" class="save-button">
                      <i class="fas fa-save"></i> Save Feedback
                    </button>
                  </div>
                </div>
              </div>
            </div>
          </div>

          <!-- Review Actions -->
          <div class="review-actions">
            <button 
              class="submit-review-button" 
              :disabled="!canSubmitReview || reviewCompleted" 
              @click="submitReview(true)"
            >
              <i class="fas fa-check-double"></i> Approve Incident
            </button>
            <button 
              class="reject-review-button" 
              :disabled="!canSubmitReview || reviewCompleted" 
              @click="submitReview(false)"
            >
              <i class="fas fa-ban"></i> Reject Incident
            </button>
            
            <div v-if="reviewCompleted" class="review-complete">
              This review has been completed
            </div>
            
            <div v-else-if="!canSubmitReview" class="review-warning">
              <i class="fas fa-exclamation-circle"></i>
              You must approve or reject each mitigation and the assessment before submitting
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Popup Modal -->
    <PopupModal />
  </div>
</template>

<script>
import axios from 'axios';
import { API_ENDPOINTS } from '../../config/api.js';
import { PopupService, PopupModal } from '@/modules/popup';
import CustomDropdown from '@/components/CustomDropdown.vue';
import CollapsibleTable from '@/components/CollapsibleTable.vue';
import './IncidentUserTask.css'; // Import the CSS file

export default {
  name: 'IncidentUserTasks',
  components: {
    PopupModal,
    CustomDropdown,
    CollapsibleTable
  },
  data() {
    return {
      userIncidents: [],
      reviewerTasks: [],
      users: [],
      selectedUserId: '',
      userFilterConfig: {
        name: 'User',
        label: 'User',
        defaultLabel: 'All Users',
        values: []
      },
      loading: true,
      error: null,
      showMitigationWorkflow: false,
      showReviewerWorkflow: false,
      loadingMitigations: false,
      mitigationSteps: [],
      selectedIncidentId: null,
      activeTab: 'user',
      mitigationReviewData: {},
      currentReviewTask: null,
      reviewCompleted: false,
      reviewApproved: false,
      previousVersions: {},
      showQuestionnaire: false,
      questionnaireReviewData: {},
      assessmentFeedback: {},
      assessmentFeedbackForUser: null,
      questionnaireData: {
        cost: '',
        impact: '',
        financialImpact: '',
        reputationalImpact: '',
        operationalImpact: '',
        financialLoss: '',
        systemDowntime: '',
        recoveryTime: '',
        riskRecurrence: '',
        improvementInitiative: ''
      },
      expandedSections: {
        approved: false,
        rejected: false,
        pendingReview: false,
        assigned: false,
        reviewerPending: false,
        reviewerApproved: false
      },
      approvedIncidents: [],
      rejectedIncidents: [],
      pendingReviewIncidents: [],
      assignedIncidents: [],
      pendingReviewerTasks: [],
      approvedReviewerTasks: [],
      currentStep: 0
    }
  },
  computed: {
    allStepsCompleted() {
      // Only check rejected or unreviewed steps, ignore approved ones
      const stepsToCheck = this.mitigationSteps.filter(step => step.approved === false || step.approved === null);
      return stepsToCheck.length > 0 && 
             stepsToCheck.every(step => step.status === 'Completed');
    },
    canSubmitReview() {
      const mitigationsValid = Object.values(this.mitigationReviewData).every(m => 
        m.approved === true || (m.approved === false && m.remarks && m.remarks.trim() !== '')
      );
      
      const assessmentValid = this.assessmentFeedback.approved !== undefined && 
        (this.assessmentFeedback.approved === true || 
         (this.assessmentFeedback.approved === false && this.assessmentFeedback.remarks && this.assessmentFeedback.remarks.trim() !== ''));
      
      return mitigationsValid && assessmentValid;
    },
    hasRejectedOrNewSteps() {
      return this.mitigationSteps.some(step => step.approved === false || step.approved === null);
    },
    rejectedStepsCompleted() {
      const rejectedOrNewSteps = this.mitigationSteps.filter(step => step.approved === false || step.approved === null);
      return rejectedOrNewSteps.length > 0 && 
             rejectedOrNewSteps.every(step => step.status === 'Completed');
    },
    isQuestionnaireValid() {
      // All fields are optional, so always return true
      return true;
    },
    isAuditFinding() {
      if (!this.userIncidents || !Array.isArray(this.userIncidents)) return false;
      const task = this.userIncidents.find(t => t.id === this.selectedIncidentId);
      return task && task.itemType === 'audit_finding';
    },
    isIncidentRejected() {
      if (!this.userIncidents || !Array.isArray(this.userIncidents)) return false;
      const task = this.userIncidents.find(t => t.id === this.selectedIncidentId);
      return task && task.Status === 'Rejected';
    },
    currentIncidentDetails() {
      if (!this.userIncidents || !Array.isArray(this.userIncidents)) return {};
      return this.userIncidents.find(t => t.id === this.selectedIncidentId) || {};
    },
    userTaskTableHeaders() {
      return [
        { key: 'id', label: 'ID', sortable: true, width: '8%' },
        { key: 'Title', label: 'Title', sortable: true, width: '30%' },
        { key: 'Origin', label: 'Origin', sortable: true, width: '15%' },
        { key: 'Priority', label: 'Priority', sortable: true, width: '15%' },
        { key: 'MitigationDueDate', label: 'Due Date', sortable: true, width: '15%' },
        { key: 'actions', label: 'Actions', sortable: false, width: '17%' }
      ];
    },
    reviewerTaskTableHeaders() {
      return [
        { key: 'id', label: 'ID', sortable: true, width: '8%' },
        { key: 'Title', label: 'Title', sortable: true, width: '30%' },
        { key: 'Origin', label: 'Origin', sortable: true, width: '15%' },
        { key: 'Priority', label: 'Priority', sortable: true, width: '15%' },
        { key: 'AssignerId', label: 'Assigned By', sortable: true, width: '15%' },
        { key: 'actions', label: 'Actions', sortable: false, width: '17%' }
      ];
    },
    userTaskSections() {
      return [
        {
          name: 'Approved',
          statusKey: 'approved',
          statusClass: 'approved',
          tasks: this.approvedIncidents.map(i => ({ ...i, actions: 'view' }))
        },
        {
          name: 'Rejected',
          statusKey: 'rejected',
          statusClass: 'rejected',
          tasks: this.rejectedIncidents.map(i => ({ ...i, actions: 'resubmit' }))
        },
        {
          name: 'Pending Review',
          statusKey: 'pendingReview',
          statusClass: 'pending-review',
          tasks: this.pendingReviewIncidents.map(i => ({ ...i, actions: 'view' }))
        },
        {
          name: 'Assigned',
          statusKey: 'assigned',
          statusClass: 'assigned',
          tasks: this.assignedIncidents.map(i => ({ ...i, actions: 'view' }))
        }
      ];
    },
    reviewerTaskSections() {
      return [
        {
          name: 'Pending Review',
          statusKey: 'reviewerPending',
          statusClass: 'pending-review',
          tasks: this.pendingReviewerTasks.map(i => ({ ...i, actions: 'review' }))
        },
        {
          name: 'Approved',
          statusKey: 'reviewerApproved',
          statusClass: 'approved',
          tasks: this.approvedReviewerTasks.map(i => ({ ...i, actions: 'view' }))
        }
      ];
    }
  },
  mounted() {
    this.fetchUsers();
    this.initializeFromQuery();
    this.setDefaultUser();
  },
  methods: {
    fetchUsers() {
      axios.get(API_ENDPOINTS.CUSTOM_USERS)
        .then(response => {
          console.log('User data received:', response.data);
          this.users = response.data;
          // Update the userFilterConfig values
          this.userFilterConfig.values = [
            { value: '', label: 'All Users' },
            ...this.users.map(user => ({
              value: user.UserId,
              label: `${user.UserName} (${user.role})`
            }))
          ];
          this.loading = false;
          // Set default user after users are loaded
          this.setDefaultUser();
        })
        .catch(error => {
          console.error('Error fetching users:', error);
          this.error = `Failed to fetch users: ${error.message}`;
          this.loading = false;
        });
    },
    setDefaultUser() {
      // Get current user from localStorage using the correct keys per memory
      const currentUser = localStorage.getItem('user_name') || localStorage.getItem('user');
      if (currentUser && this.users.length > 0) {
        // Try to find the user by name
        let userData;
        try {
          // Handle if user is stored as JSON object
          userData = JSON.parse(currentUser);
        } catch (e) {
          // Handle if user is stored as plain string
          userData = { UserName: currentUser };
        }
        
        const userName = userData.UserName || userData.username || userData.name || currentUser;
        const foundUser = this.users.find(user => 
          user.UserName === userName || 
          user.username === userName ||
          user.UserName.toLowerCase() === userName.toLowerCase()
        );
        
        if (foundUser) {
          this.selectedUserId = foundUser.UserId;
          // Add a small delay to ensure UI updates properly
          this.$nextTick(() => {
            this.fetchData();
          });
        } else {
          console.log('User not found in users list:', userName, 'Available users:', this.users.map(u => u.UserName));
        }
      }
    },
    switchToReviewerTab() {
      console.log('Switching to reviewer tab');
      this.activeTab = 'reviewer';
      if (this.selectedUserId) {
        console.log('Refreshing data for reviewer tab');
        this.fetchData();
        
        // Ensure sections are expanded properly
        this.$nextTick(() => {
          // Default to showing pending reviews first if any exist
          if (this.pendingReviewerTasks.length > 0) {
            this.expandedSections.reviewerPending = true;
            this.expandedSections.reviewerApproved = false;
          } else if (this.approvedReviewerTasks.length > 0) {
            this.expandedSections.reviewerApproved = true;
          }
        });
      }
    },
    fetchData() {
      if (!this.selectedUserId) {
        this.userIncidents = [];
        this.reviewerTasks = [];
        return;
      }
      
      this.loading = true;
      
      // Fetch both incidents and audit findings for the user
      Promise.all([
        axios.get(API_ENDPOINTS.USER_INCIDENTS(this.selectedUserId)),
        axios.get(API_ENDPOINTS.USER_AUDIT_FINDINGS(this.selectedUserId)),
        axios.get(API_ENDPOINTS.INCIDENT_REVIEWER_TASKS(this.selectedUserId)),
        axios.get(API_ENDPOINTS.AUDIT_FINDING_REVIEWER_TASKS(this.selectedUserId))
      ])
      .then(([incidentsResponse, auditFindingsResponse, incidentReviewerResponse, auditReviewerResponse]) => {
        // Combine incidents and audit findings
        const incidents = incidentsResponse.data || [];
        const auditFindings = auditFindingsResponse.data || [];
        
        // Mark each item with its type for easier identification
        const markedIncidents = incidents.map(item => ({ ...item, itemType: 'incident' }));
        const markedAuditFindings = auditFindings.map(item => ({ ...item, itemType: 'audit_finding' }));
        
        // Combine and deduplicate by ID
        const combinedUserTasks = [...markedIncidents, ...markedAuditFindings];
        const uniqueUserTasks = combinedUserTasks.filter((task, index, array) => 
          index === array.findIndex(t => t.id === task.id)
        );
        this.userIncidents = uniqueUserTasks;
        
        // Filter incidents by status
        this.approvedIncidents = this.userIncidents.filter(incident => incident.Status === 'Approved');
        this.rejectedIncidents = this.userIncidents.filter(incident => incident.Status === 'Rejected');
        this.pendingReviewIncidents = this.userIncidents.filter(incident => 
          incident.Status === 'Pending Review' || incident.Status === 'Under Review'
        );
        this.assignedIncidents = this.userIncidents.filter(incident => 
          !['Approved', 'Rejected', 'Pending Review', 'Under Review'].includes(incident.Status)
        );
        
        // Set default expanded section based on data
        this.expandedSections = {
          approved: this.approvedIncidents.length > 0,
          rejected: this.rejectedIncidents.length > 0,
          pendingReview: this.pendingReviewIncidents.length > 0,
          assigned: this.assignedIncidents.length === 0 ? true : this.assignedIncidents.length < 5
        };
        
        // Combine reviewer tasks
        const incidentReviewerTasks = incidentReviewerResponse.data || [];
        const auditReviewerTasks = auditReviewerResponse.data || [];
        
        const markedIncidentReviewerTasks = incidentReviewerTasks.map(item => ({ ...item, itemType: 'incident' }));
        const markedAuditReviewerTasks = auditReviewerTasks.map(item => ({ ...item, itemType: 'audit_finding' }));
        
        // Combine and deduplicate reviewer tasks by ID
        const combinedReviewerTasks = [...markedIncidentReviewerTasks, ...markedAuditReviewerTasks];
        const uniqueReviewerTasks = combinedReviewerTasks.filter((task, index, array) => 
          index === array.findIndex(t => t.id === task.id)
        );
        this.reviewerTasks = uniqueReviewerTasks;
        
        // Filter reviewer tasks
        this.approvedReviewerTasks = this.reviewerTasks.filter(task => task.Status === 'Approved');
        this.pendingReviewerTasks = this.reviewerTasks.filter(task => task.Status !== 'Approved');
        
        // Set default expanded sections for reviewer tasks
        this.expandedSections.reviewerPending = this.pendingReviewerTasks.length > 0;
        this.expandedSections.reviewerApproved = this.approvedReviewerTasks.length > 0 && this.pendingReviewerTasks.length === 0;
        
        console.log('Combined user tasks:', this.userIncidents);
        console.log('Combined reviewer tasks:', this.reviewerTasks);
        console.log('Debug - Incident reviewer tasks:', incidentReviewerTasks);
        console.log('Debug - Audit reviewer tasks:', auditReviewerTasks);
        console.log('Debug - Final reviewerTasks length:', this.reviewerTasks.length);
        
        this.loading = false;
        this.error = null;
      })
      .catch(error => {
        console.error('Error fetching data:', error);
        this.error = `Failed to fetch data: ${error.message}`;
        this.loading = false;
      });
    },
    getUserName(userId) {
      const user = this.users.find(u => u.UserId == userId);
      return user ? user.UserName : 'Unknown';
    },
    viewMitigations(incidentId) {
      console.log('viewMitigations called with ID:', incidentId);
      
      // Convert incidentId to number if it's a string
      const id = typeof incidentId === 'string' ? parseInt(incidentId, 10) : incidentId;
      
      // Safety check for userIncidents array
      if (!this.userIncidents || !Array.isArray(this.userIncidents)) {
        console.error('User incidents not loaded');
        PopupService.error('Task data not loaded. Please refresh the page and try again.');
        return;
      }

      // Find the task to determine if it's an audit finding or incident
      const task = this.userIncidents.find(t => t.id === id);
      
      if (!task) {
        console.error('Task not found for ID:', id);
        PopupService.error(`Error: Task not found for ID ${id}`);
        return;
      }
      
      console.log('Found task:', task);
      const isAuditFinding = task && task.itemType === 'audit_finding';
      
      // Set these first to ensure UI updates
      this.selectedIncidentId = id;
      this.showMitigationWorkflow = true;
      this.loadingMitigations = true;
      this.assessmentFeedbackForUser = null;
      
      // Force a UI update
      this.$nextTick(() => {
        console.log('showMitigationWorkflow set to:', this.showMitigationWorkflow);
        
        // Use appropriate endpoints based on task type
        const mitigationsEndpoint = isAuditFinding
          ? API_ENDPOINTS.AUDIT_FINDING_MITIGATIONS(id)
          : API_ENDPOINTS.INCIDENT_MITIGATIONS(id);
        
        const reviewEndpoint = isAuditFinding
          ? API_ENDPOINTS.AUDIT_FINDING_REVIEW_DATA(id)
          : API_ENDPOINTS.INCIDENT_REVIEW_DATA(id);
        
        console.log('Fetching from endpoints:', { mitigationsEndpoint, reviewEndpoint });
        
        // Get the mitigation steps and assessment feedback
        Promise.all([
          axios.get(mitigationsEndpoint),
          axios.get(reviewEndpoint)
        ])
        .then(([mitigationsResponse, reviewResponse]) => {
          console.log(`${isAuditFinding ? 'Audit finding' : 'Incident'} mitigations received:`, mitigationsResponse.data);
          console.log(`${isAuditFinding ? 'Audit finding' : 'Incident'} review data received:`, reviewResponse.data);
          
          // Debug the raw mitigation data
          if (mitigationsResponse.data && mitigationsResponse.data.mitigations) {
            console.log('DEBUG: Raw mitigations from backend:', mitigationsResponse.data.mitigations);
            Object.keys(mitigationsResponse.data.mitigations).forEach(key => {
              const mitigation = mitigationsResponse.data.mitigations[key];
              console.log(`DEBUG: Mitigation ${key} raw data:`, mitigation);
            });
          } else {
            console.warn('No mitigations data found in response');
          }
          
          this.mitigationSteps = this.parseMitigations(mitigationsResponse.data);
          console.log('Parsed mitigation steps:', this.mitigationSteps);
          
          // Check for assessment feedback from reviewer
          if (reviewResponse.data && reviewResponse.data.assessment_feedback) {
            this.assessmentFeedbackForUser = reviewResponse.data.assessment_feedback;
            console.log('Assessment feedback:', this.assessmentFeedbackForUser);
          }
          
          // Pre-fill questionnaire data if previous data exists
          if (mitigationsResponse.data.previous_assessment_data && 
              Object.keys(mitigationsResponse.data.previous_assessment_data).length > 0) {
            this.questionnaireData = {
              ...this.questionnaireData,
              ...mitigationsResponse.data.previous_assessment_data
            };
            console.log('Pre-filled questionnaire data:', this.questionnaireData);
          }
          
          this.loadingMitigations = false;
        })
        .catch(error => {
          console.error(`Error fetching ${isAuditFinding ? 'audit finding' : 'incident'} data:`, error);
          if (error.response) {
            console.error('Response data:', error.response.data);
            console.error('Response status:', error.response.status);
          }
          PopupService.error(`Error loading data: ${error.message}`);
          this.mitigationSteps = [];
          this.assessmentFeedbackForUser = null;
          this.loadingMitigations = false;
        });
      });
    },
    parseMitigations(response) {
      // Handle the new enhanced response format
      if (response && response.mitigations) {
        const mitigations = response.mitigations;
        const keys = Object.keys(mitigations);
        const steps = [];
        
        // Sort keys numerically
        keys.sort((a, b) => Number(a) - Number(b));
        
        for (const key of keys) {
          const mitigation = mitigations[key];
          
          // Handle both old and new format
          let description, approved, remarks, status;
          if (typeof mitigation === 'string') {
            // Old format - just a string description
            description = mitigation;
            approved = null;
            remarks = null;
            status = 'Not Started';
          } else {
            // New format - object with feedback
            description = mitigation.description || mitigation;
            approved = mitigation.approved;
            remarks = mitigation.remarks;
            status = mitigation.status || 'Not Started';
          }
          
          console.log(`DEBUG: Parsing mitigation ${key} - approved: ${approved}, remarks: ${remarks}, description: ${description}`);
          
          steps.push({
            title: `Step ${key}`,
            description: description,
            status: status,
            approved: approved,
            remarks: remarks,
            previousComments: mitigation.comments || '',
            comments: '', // Start with empty for new comments
            'aws-file_link': mitigation['aws-file_link'] || null,
            fileName: mitigation.fileName || null
          });
        }
        return steps;
      }
      
      // Handle legacy format or direct mitigation data
      const data = response.mitigations || response;
      
      // Handle the numbered object format like {"1": "Step 1 text", "2": "Step 2 text", ...}
      if (data && typeof data === 'object' && !Array.isArray(data)) {
        // Check if it's a numbered format
        const keys = Object.keys(data);
        if (keys.length > 0 && !isNaN(Number(keys[0]))) {
          const steps = [];
          // Sort keys numerically
          keys.sort((a, b) => Number(a) - Number(b));
          
          for (const key of keys) {
            steps.push({
              title: `Step ${key}`,
              description: data[key],
              status: 'Not Started',
              approved: null,
              remarks: null,
              comments: '',
              'aws-file_link': null,
              fileName: null
            });
          }
          return steps;
        }
      }
      
      // If it's already an array, return it
      if (Array.isArray(data)) {
        return data;
      }
      
      // If data is a string, try to parse it as JSON
      if (typeof data === 'string') {
        try {
          const parsedData = JSON.parse(data);
          if (parsedData && typeof parsedData === 'object' && !Array.isArray(parsedData)) {
            return this.parseMitigations({ mitigations: parsedData });
          }
          return Array.isArray(parsedData) ? parsedData : [parsedData];
        } catch (e) {
          console.error('Error parsing mitigation JSON:', e);
          return [{ title: 'Mitigation', description: data, approved: null, remarks: null }];
        }
      }
      
      // Default fallback
      return [{ title: 'Mitigation', description: 'No detailed mitigation steps available', approved: null, remarks: null }];
    },
    closeMitigationModal() {
      this.showMitigationWorkflow = false;
      this.mitigationSteps = [];
      this.selectedIncidentId = null;
      this.showQuestionnaire = false;
      this.currentStep = 0;
      
      // Reset questionnaire data
      this.questionnaireData = {
        cost: '',
        impact: '',
        financialImpact: '',
        reputationalImpact: '',
        operationalImpact: '',
        financialLoss: '',
        systemDowntime: '',
        recoveryTime: '',
        riskRecurrence: '',
        improvementInitiative: ''
      };
    },
    updateStepStatus(index, status) {
      console.log(`Updating step ${index + 1} status to ${status}`);
      
      // Prevent editing of approved steps
      if (this.mitigationSteps[index].approved === true) {
        PopupService.warning('This mitigation step has been approved by the reviewer and cannot be modified.');
        return;
      }
      
      // Only allow updates to rejected or unreviewed steps
      if (this.mitigationSteps[index].approved === false || this.mitigationSteps[index].approved === null) {
        this.mitigationSteps[index].status = status;
      }
    },
    submitIncidentAssessment() {
      // Safety check for userIncidents array
      if (!this.userIncidents || !Array.isArray(this.userIncidents)) {
        console.error('User incidents not loaded');
        PopupService.error('Task data not loaded. Please refresh the page and try again.');
        return;
      }

      // Find the task to determine if it's an audit finding or incident
      const task = this.userIncidents.find(t => t.id === this.selectedIncidentId);
      const isAuditFinding = task && task.itemType === 'audit_finding';
      
      this.loading = true;
      
      // Prepare the mitigation data
      const mitigationData = {};
      this.mitigationSteps.forEach((step, index) => {
        const stepNumber = (index + 1).toString();
        
        // Combine previous comments with new comments
        let combinedComments = '';
        const hasPreviousComments = step.previousComments && step.previousComments.trim();
        const hasNewComments = step.comments && step.comments.trim();
        
        if (hasPreviousComments && hasNewComments) {
          combinedComments = `Previous: ${step.previousComments.trim()}\n\nNew: ${step.comments.trim()}`;
        } else if (hasPreviousComments) {
          combinedComments = step.previousComments.trim();
        } else if (hasNewComments) {
          combinedComments = step.comments.trim();
        }
        
        mitigationData[stepNumber] = {
          description: step.description,
          status: step.status || 'Completed',
          comments: combinedComments,
          "aws-file_link": step['aws-file_link'],
          fileName: step.fileName,
          approved: step.approved, // Include approval status
          remarks: step.remarks    // Include reviewer remarks
        };
      });
      
      // Prepare questionnaire data for assessment
      const extractedInfo = {
        cost: this.questionnaireData.cost || '',
        impact: this.questionnaireData.impact || '',
        financialImpact: this.questionnaireData.financialImpact || '',
        reputationalImpact: this.questionnaireData.reputationalImpact || '',
        operationalImpact: this.questionnaireData.operationalImpact || '',
        financialLoss: this.questionnaireData.financialLoss || '',
        systemDowntime: this.questionnaireData.systemDowntime || '',
        recoveryTime: this.questionnaireData.recoveryTime || '',
        riskRecurrence: this.questionnaireData.riskRecurrence || '',
        improvementInitiative: this.questionnaireData.improvementInitiative || '',
        mitigations: mitigationData,
        submittedAt: new Date().toISOString()
      };
      
      // Use appropriate endpoint based on task type
      const submitEndpoint = isAuditFinding
        ? API_ENDPOINTS.SUBMIT_AUDIT_FINDING_ASSESSMENT
        : API_ENDPOINTS.SUBMIT_INCIDENT_ASSESSMENT;
      
      axios.post(submitEndpoint, {
        incident_id: this.selectedIncidentId,
        user_id: this.selectedUserId,
        extracted_info: extractedInfo
      })
      .then(response => {
        console.log(`${isAuditFinding ? 'Audit finding' : 'Incident'} assessment submitted:`, response.data);
        this.loading = false;
        this.closeMitigationModal();
        PopupService.success(`${isAuditFinding ? 'Audit finding' : 'Incident'} assessment submitted for review successfully!`);
        
        // Refresh the tasks list
        this.fetchData();
      })
      .catch(error => {
        console.error(`Error submitting ${isAuditFinding ? 'audit finding' : 'incident'} assessment:`, error);
        this.loading = false;
        PopupService.error('Failed to submit assessment. Please try again.');
      });
    },
    closeReviewerModal() {
      this.showReviewerWorkflow = false;
      this.currentReviewTask = null;
      this.mitigationReviewData = {};
      this.previousVersions = {};
      this.reviewCompleted = false;
      this.reviewApproved = false;
    },
    approveMitigation(id, approved) {
      const updatedMitigation = {
        ...this.mitigationReviewData[id],
        approved: approved,
        reviewer_submitted_date: new Date().toISOString()
      };
      
      if (approved) {
        updatedMitigation.remarks = '';
      }
      
      this.mitigationReviewData = {
        ...this.mitigationReviewData,
        [id]: updatedMitigation
      };
    },
    approveAssessment(approved) {
      this.assessmentFeedback = {
        approved: approved,
        remarks: approved ? '' : this.assessmentFeedback.remarks || ''
      };
      
      console.log('Assessment feedback updated:', this.assessmentFeedback);
    },
    submitReview(approved) {
      if (!this.canSubmitReview) {
        PopupService.warning('Please complete the review of all mitigations');
        return;
      }
      
      const isAuditFinding = this.currentReviewTask && this.currentReviewTask.itemType === 'audit_finding';
      this.loading = true;
      
      // Prepare mitigation feedback for backend
      const mitigationFeedback = {};
      Object.keys(this.mitigationReviewData).forEach(id => {
        const mitigation = this.mitigationReviewData[id];
        mitigationFeedback[id] = {
          approved: mitigation.approved,
          remarks: mitigation.remarks || null
        };
      });
      
      const reviewData = {
        incident_id: this.currentReviewTask.id,
        approved: approved,
        reviewer_id: this.selectedUserId, // This is the reviewer performing the review
        mitigation_feedback: mitigationFeedback,
        assessment_feedback: this.assessmentFeedback
      };
      
      // For audit findings, add overall_decision parameter
      if (isAuditFinding) {
        reviewData.overall_decision = approved ? 'approved' : 'rejected';
      }
      
      console.log(`Submitting ${isAuditFinding ? 'audit finding' : 'incident'} review with mitigation feedback:`, reviewData);
      
      // Use appropriate endpoint based on task type
      const reviewEndpoint = isAuditFinding
        ? API_ENDPOINTS.COMPLETE_AUDIT_FINDING_REVIEW
        : API_ENDPOINTS.COMPLETE_INCIDENT_REVIEW;
      
      axios.post(reviewEndpoint, reviewData)
        .then(response => {
          console.log(`${isAuditFinding ? 'Audit finding' : 'Incident'} review completed:`, response.data);
          this.loading = false;
          
          // Remove this task from the list
          const index = this.reviewerTasks.findIndex(t => t.id === this.currentReviewTask.id);
          if (index !== -1) {
            this.reviewerTasks.splice(index, 1);
          }
          
          this.reviewCompleted = true;
          this.reviewApproved = approved;
          
          PopupService.success(`${isAuditFinding ? 'Audit finding' : 'Incident'} ${approved ? 'approved' : 'rejected'} successfully!`);
          
          setTimeout(() => {
            this.closeReviewerModal();
          }, 2500);
        })
        .catch(error => {
          console.error(`Error completing ${isAuditFinding ? 'audit finding' : 'incident'} review:`, error);
          this.loading = false;
          PopupService.error('Failed to submit review. Please try again.');
        });
    },
    updateRemarks(id) {
      if (!this.mitigationReviewData[id].remarks.trim()) {
        PopupService.warning('Please provide remarks for rejection');
        return;
      }
      
      this.mitigationReviewData = {
        ...this.mitigationReviewData
      };
      
      console.log(`Mitigation ${id} remarks updated successfully`);
    },
    handleFileUpload(event, index) {
      const file = event.target.files[0];
      if (!file) return;
      
      if (file.size > 5 * 1024 * 1024) {
        PopupService.error('File size exceeds 5MB limit');
        event.target.value = '';
        return;
      }
      
      // Show loading indicator
      this.mitigationSteps[index].uploading = true;
      
      // Create FormData for file upload
      const formData = new FormData();
      formData.append('file', file);
      formData.append('incidentId', this.selectedIncidentId);
      formData.append('mitigationNumber', index + 1);
      
      axios.post(API_ENDPOINTS.UPLOAD_FILE, formData, {
        headers: {
          'Content-Type': 'multipart/form-data'
        }
      })
      .then(response => {
        console.log('File processed successfully:', response.data);
        
        if (response.data.success) {
          this.mitigationSteps[index]['aws-file_link'] = response.data.file_url;
          this.mitigationSteps[index].fileName = file.name;
          
          PopupService.success('File uploaded successfully');
        } else {
          PopupService.error('Error uploading file: ' + response.data.error);
        }
      })
      .catch(error => {
        console.error('Error processing file:', error);
        if (error.response && error.response.data && error.response.data.error) {
          PopupService.error('Error uploading file: ' + error.response.data.error);
        } else {
          PopupService.error('Error uploading file. Please try again.');
        }
      })
      .finally(() => {
        this.mitigationSteps[index].uploading = false;
      });
    },
    reviewMitigations(task) {
      const isAuditFinding = task && task.itemType === 'audit_finding';
      console.log(`Starting reviewMitigations with ${isAuditFinding ? 'audit finding' : 'incident'} task:`, task);
      
      this.currentReviewTask = task;
      this.selectedIncidentId = task.id;
      this.loadingMitigations = true;
      this.showReviewerWorkflow = true;
      this.previousVersions = {};
      this.assessmentFeedback = {};
      
      // Use appropriate endpoint based on task type
      const reviewEndpoint = isAuditFinding
        ? API_ENDPOINTS.AUDIT_FINDING_REVIEW_DATA(task.id)
        : API_ENDPOINTS.INCIDENT_REVIEW_DATA(task.id);
      
      // Get review data (includes questionnaire, previous versions, and assessment feedback)
      axios.get(reviewEndpoint)
        .then(response => {
          console.log(`${isAuditFinding ? 'Audit finding' : 'Incident'} review data:`, response.data);
          
          if (response.data) {
            this.mitigationReviewData = response.data.mitigations || {};
            this.questionnaireReviewData = response.data.questionnaire_data || {};
            this.previousVersions = response.data.previous_versions || {};
            
            // Load existing assessment feedback if review is completed
            if (response.data.assessment_feedback) {
              this.assessmentFeedback = response.data.assessment_feedback;
            }
            
            const isCompleted = response.data.approval_entry?.review_completed;
            this.reviewCompleted = isCompleted;
            this.reviewApproved = response.data.approval_entry?.approved_rejected === 'Approved';
            
            this.loadingMitigations = false;
          } else {
            this.mitigationReviewData = {};
            this.questionnaireReviewData = {};
            this.previousVersions = {};
            this.assessmentFeedback = {};
            this.loadingMitigations = false;
          }
        })
        .catch(error => {
          console.error(`Error fetching ${isAuditFinding ? 'audit finding' : 'incident'} review data:`, error);
          this.mitigationReviewData = {};
          this.questionnaireReviewData = {};
          this.previousVersions = {};
          this.assessmentFeedback = {};
          this.loadingMitigations = false;
        });
    },
    formatDateTime(dateString) {
      if (!dateString) return '';
      
      const date = new Date(dateString);
      return date.toLocaleDateString() + ' ' + date.toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'});
    },
    formatDate(dateString) {
      if (!dateString) return 'Not set';
      
      const date = new Date(dateString);
      return date.toLocaleDateString();
    },
    getDueStatusClass(dateString) {
      if (!dateString) return '';
      
      const dueDate = new Date(dateString);
      const today = new Date();
      
      dueDate.setHours(0, 0, 0, 0);
      today.setHours(0, 0, 0, 0);
      
      const daysLeft = Math.floor((dueDate - today) / (1000 * 60 * 60 * 24));
      
      if (daysLeft < 0) return 'overdue';
      if (daysLeft <= 3) return 'urgent';
      if (daysLeft <= 7) return 'warning';
      return 'on-track';
    },
    getDueStatusText(dateString) {
      if (!dateString) return '';
      
      const dueDate = new Date(dateString);
      const today = new Date();
      
      dueDate.setHours(0, 0, 0, 0);
      today.setHours(0, 0, 0, 0);
      
      const daysLeft = Math.floor((dueDate - today) / (1000 * 60 * 60 * 24));
      
      if (daysLeft < 0) return `(Delayed by ${Math.abs(daysLeft)} days)`;
      if (daysLeft === 0) return '(Due today)';
      if (daysLeft === 1) return '(Due tomorrow)';
      return `(${daysLeft} days left)`;
    },
    getPreviousMitigation(id) {
      if (!this.previousVersions || typeof this.previousVersions !== 'object') {
        return null;
      }
      
      if (!this.previousVersions[id]) {
        return null;
      }
      
      return this.previousVersions[id];
    },
    isStepActive(index) {
      const step = this.mitigationSteps[index];
      return step.approved === false || step.approved === null;
    },
    
    isStepLocked(index) {
      const step = this.mitigationSteps[index];
      return step.approved === true;
    },
    isOverdue(dateString) {
      if (!dateString) return false;
      const dueDate = new Date(dateString);
      const today = new Date();
      dueDate.setHours(0, 0, 0, 0);
      today.setHours(0, 0, 0, 0);
      return dueDate < today;
    },
    initializeFromQuery() {
      // Initialize from query parameters if provided
      const query = this.$route.query;
      if (query.userId) {
        this.selectedUserId = query.userId;
      }
      if (query.taskId) {
        this.viewMitigations(query.taskId);
      }
      if (query.mode === 'reviewer' && query.taskId) {
        // Switch to reviewer tab and open reviewer workflow
        this.activeTab = 'reviewer';
        this.$nextTick(() => {
          const task = { id: query.taskId };
          this.reviewMitigations(task);
        });
      }
    },
    
    // Client-side validation methods for questionnaire
    validateCurrencyInput(fieldName, event) {
      const value = event.target.value;
      
      // Allow empty values (optional fields)
      if (!value || value === '') return;
      
      // Remove any non-numeric characters except decimal point
      const numericValue = value.replace(/[^0-9.]/g, '');
      
      // Validate format
      const currencyPattern = /^[0-9]+(\.[0-9]{0,2})?$/;
      if (!currencyPattern.test(numericValue)) {
        event.target.setCustomValidity('Please enter a valid amount (e.g., 1000.50)');
      } else {
        const amount = parseFloat(numericValue);
        if (amount < 0) {
          event.target.setCustomValidity('Amount cannot be negative');
        } else if (amount > 999999999.99) {
          event.target.setCustomValidity('Amount exceeds maximum allowed value');
        } else {
          event.target.setCustomValidity('');
        }
      }
      
      // Update the model with cleaned value
      this.questionnaireData[fieldName] = numericValue;
    },
    
    validateHoursInput(fieldName, event) {
      const value = event.target.value;
      
      // Allow empty values (optional fields)
      if (!value || value === '') return;
      
      // Validate format
      const hoursPattern = /^[0-9]+(\.[0-9]{0,2})?$/;
      if (!hoursPattern.test(value)) {
        event.target.setCustomValidity('Please enter a valid number of hours (e.g., 8.5)');
      } else {
        const hours = parseFloat(value);
        if (hours < 0) {
          event.target.setCustomValidity('Hours cannot be negative');
        } else if (hours > 8760) {
          event.target.setCustomValidity('Hours exceeds reasonable maximum (8760 = 1 year)');
        } else {
          event.target.setCustomValidity('');
        }
      }
    },
    toggleSection(section) {
      this.expandedSections[section] = !this.expandedSections[section];
    },
    testEndpoints() {
      // Safety check for userIncidents array
      if (!this.userIncidents || !Array.isArray(this.userIncidents) || this.userIncidents.length === 0) {
        PopupService.error('No incidents available for testing');
        return;
      }
      
      const testId = this.userIncidents[0].id;
      const isAuditFinding = this.userIncidents[0].itemType === 'audit_finding';
      
      console.log('Testing API endpoints with ID:', testId);
      
      // Test endpoints
      const mitigationsEndpoint = isAuditFinding
        ? API_ENDPOINTS.AUDIT_FINDING_MITIGATIONS(testId)
        : API_ENDPOINTS.INCIDENT_MITIGATIONS(testId);
      
      const reviewEndpoint = isAuditFinding
        ? API_ENDPOINTS.AUDIT_FINDING_REVIEW_DATA(testId)
        : API_ENDPOINTS.INCIDENT_REVIEW_DATA(testId);
      
      // Test the mitigations endpoint
      axios.get(mitigationsEndpoint)
        .then(response => {
          console.log('Mitigations endpoint test successful:', response.data);
          PopupService.success('Mitigations endpoint test successful');
        })
        .catch(error => {
          console.error('Mitigations endpoint test failed:', error);
          PopupService.error(`Mitigations endpoint test failed: ${error.message}`);
        });
      
      // Test the review endpoint
      axios.get(reviewEndpoint)
        .then(response => {
          console.log('Review endpoint test successful:', response.data);
          PopupService.success('Review endpoint test successful');
        })
        .catch(error => {
          console.error('Review endpoint test failed:', error);
          PopupService.error(`Review endpoint test failed: ${error.message}`);
        });
    },
    handleUserTaskClick(task) {
      if (task.actions === 'view') this.viewMitigations(task.id);
      else if (task.actions === 'resubmit') this.viewMitigations(task.id); // Could be a resubmit modal if needed
    },
    handleReviewerTaskClick(task) {
      if (task.actions === 'review') this.reviewMitigations(task);
      else if (task.actions === 'view') this.reviewMitigations(task);
    }
  }
}
</script>

<style scoped>
@import './IncidentUserTask.css';
</style> 