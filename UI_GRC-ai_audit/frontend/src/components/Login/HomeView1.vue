<template>
  <div class="home-container">
    <main class="main-content">
      <!-- Hero Section -->
      <section class="hero-section">
        <div class="hero-background">
          <div class="hero-gradient"></div>
          <div class="floating-elements">
            <div class="floating-element" v-for="n in 6" :key="n" :style="getFloatingStyle(n)"></div>
          </div>
        </div>
        
        <div class="hero-content">
          <div class="hero-text" data-aos="fade-up">
            <div class="hero-badge">
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>
                <path d="M9 12l2 2 4-4"/>
              </svg>
              ISO 27001 Certified Platform
            </div>
            
            <h1 class="hero-title">
              <span class="gradient-text">Enterprise GRC</span>
              <span class="gradient-text"> Platform</span>
              <span class="gradient-text"> with ISO 27001 Excellence</span>
            </h1>
            
            <p class="hero-description">
              Achieve and maintain ISO 27001 compliance with our comprehensive Governance, Risk, and Compliance platform. 
              Streamline your information security management system with automated controls, continuous monitoring, and expert guidance.
            </p>
            
            <div class="hero-stats">
              <div class="stat-item" v-for="(stat, index) in heroStats" :key="index" data-aos="fade-up" :data-aos-delay="index * 100">
                <div class="stat-number">{{ stat.number }}</div>
                <div class="stat-label">{{ stat.label }}</div>
              </div>
            </div>
          </div>

          <div class="hero-visual" data-aos="fade-left" data-aos-delay="200">
            <div class="dashboard-preview">
              <div class="preview-header">
                <div class="preview-controls">
                  <div class="control red"></div>
                  <div class="control yellow"></div>
                  <div class="control green"></div>
                </div>
                <div class="preview-title">ISO 27001 Compliance Dashboard</div>
              </div>
              <div class="preview-content">
                <div class="compliance-overview">
                  <div class="compliance-progress-section">
                    <div class="progress-header">
                      <h3>ISO 27001 Implementation Progress</h3>
                      <div class="progress-percentage">59% Complete</div>
                    </div>
                    <div class="progress-bar-container">
                      <div class="progress-bar">
                        <div class="progress-fill" :style="{ width: '59%' }"></div>
                      </div>
                      <div class="progress-labels">
                        <span>0%</span>
                        <span>100%</span>
                      </div>
                    </div>
                    <div class="compliance-details-grid">
                      <div class="detail-item">
                        <span class="detail-label">Implementation Time:</span>
                        <span class="detail-value">6 months</span>
                      </div>
                      <div class="detail-item">
                        <span class="detail-label">Remaining Controls:</span>
                        <span class="detail-value">41% (6 domains)</span>
                      </div>
                      <div class="detail-item">
                        <span class="detail-label">Next Audit:</span>
                        <span class="detail-value">Q2 2024</span>
                      </div>
                      <div class="detail-item">
                        <span class="detail-label">Control Domains:</span>
                        <span class="detail-value">14 Total</span>
                      </div>
                    </div>
                  </div>
                </div>
                <div class="preview-metrics-grid">
                  <div class="metric-card" v-for="metric in previewMetrics" :key="metric.title">
                    <div class="metric-icon" :class="metric.color">
                      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                        <path v-if="metric.type === 'shield'" d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>
                        <path v-if="metric.type === 'check'" d="M9 12l2 2 4-4"/>
                        <path v-if="metric.type === 'alert'" d="M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"/>
                        <path v-if="metric.type === 'document'" d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/>
                      </svg>
                    </div>
                    <div class="metric-data">
                      <div class="metric-value">{{ metric.value }}</div>
                      <div class="metric-title">{{ metric.title }}</div>
                      <div class="metric-change" :class="metric.trend">{{ metric.change }}</div>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- ISO 27001 Compliance Section -->
      <section class="iso-compliance-section">
        <div class="section-header" data-aos="fade-up">
          <!-- <div class="section-badge">ISO 27001 Implementation</div> -->
          <h2 class="section-title">Your ISO 27001 Compliance Journey</h2>
          <p class="section-description">
            Track your progress through the 14 ISO 27001 control domains with real-time monitoring, 
            automated assessments, and expert guidance. Currently at 59% overall compliance.
          </p>
        </div>
        
        <div class="compliance-overview-grid">
          <div class="compliance-chart" data-aos="fade-up">
            <h3>Overall Compliance Progress</h3>
            <div class="chart-container">
              <Doughnut :data="overallComplianceData" :options="doughnutOptions" />
            </div>
            
            <!-- Policy Popup -->
            <div v-if="showPolicyPopup" class="popup-backdrop" @click="showPolicyPopup = false">
              <div class="policy-popup" @click.stop>
                <div class="popup-header">
                  <h4>{{ popupData.title }} ({{ popupData.percentage }}%) - {{ popupData.policies.length }} Policies</h4>
                  <button class="popup-close" @click="showPolicyPopup = false">
                    <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                      <path d="M18 6L6 18M6 6l12 12"/>
                    </svg>
                  </button>
                </div>
                <div class="popup-content">
                  <div v-if="popupData.policies.length === 0" class="no-policies">
                    <p>No policies found in this category.</p>
                  </div>
                  <div v-else class="policies-list">
                    <div v-for="policy in popupData.policies" :key="policy.id" class="policy-item">
                      <div class="policy-info">
                        <h5 class="policy-name">{{ policy.name }}</h5>
                        <p class="policy-description">{{ getPolicyDescription(policy.name) }}</p>
                      </div>
                    </div>
                  </div>
                </div>
              </div>
            </div>
            <div class="chart-legend">
              <div class="legend-item" @click="showLegendPopup('applied', $event)">
                <div class="legend-color applied"></div>
                <span>Applied ({{ policyData.applied.percentage }}%)</span>
              </div>
              <div class="legend-item" @click="showLegendPopup('in_progress', $event)">
                <div class="legend-color in-progress"></div>
                <span>In Progress ({{ policyData.in_progress.percentage }}%)</span>
              </div>
              <div class="legend-item" @click="showLegendPopup('pending', $event)">
                <div class="legend-color pending"></div>
                <span>Pending ({{ policyData.pending.percentage }}%)</span>
              </div>
            </div>
          </div>

          <div class="compliance-features" data-aos="fade-up" data-aos-delay="200">
            <h3>Key Implementation Features</h3>
            <div class="features-grid">
              <div class="feature-item" v-for="(feature, index) in implementationFeatures" :key="index">
                <div class="feature-icon" :class="feature.color">
                  <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                    <path v-if="feature.type === 'automation'" d="M12 2v4M12 18v4M4.93 4.93l2.83 2.83M16.24 16.24l2.83 2.83"/>
                    <path v-if="feature.type === 'monitoring'" d="M3 3v18h18"/>
                    <path v-if="feature.type === 'assessment'" d="M9 12l2 2 4-4"/>
                    <path v-if="feature.type === 'reporting'" d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/>
                  </svg>
                </div>
                <div class="feature-content">
                  <h4 class="feature-title">{{ feature.title }}</h4>
                  <p class="feature-description">{{ feature.description }}</p>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- ISO 27001 Control Domains Section -->
      <section class="control-domains-section">
        <div class="section-header" data-aos="fade-up">
          <h2 class="section-title">ISO 27001 Control Domains</h2>
            <p class="section-description">
            Comprehensive coverage of all 14 ISO 27001 control domains with detailed implementation status and metrics.
          </p>
        </div>

        <div class="domains-grid">
          <div class="domain-card" v-for="(domain, index) in iso27001Domains" :key="index" 
               data-aos="fade-up" :data-aos-delay="index * 100">
            <div class="domain-header">
              <div class="domain-icon" :class="domain.status">
                <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <path v-if="domain.status === 'completed'" d="M9 12l2 2 4-4"/>
                  <path v-if="domain.status === 'in-progress'" d="M12 2v4M12 18v4M4.93 4.93l2.83 2.83M16.24 16.24l2.83 2.83"/>
                  <path v-if="domain.status === 'pending'" d="M12 2v4M12 18v4M4.93 4.93l2.83 2.83M16.24 16.24l2.83 2.83"/>
                  </svg>
            </div>
              <div class="domain-info">
                <h3 class="domain-title">{{ domain.title }}</h3>
                <div class="domain-progress">
                  <div class="progress-bar">
                    <div class="progress-fill" :style="{ width: domain.compliance + '%' }"></div>
          </div>
                  <span class="progress-text">{{ domain.compliance }}%</span>
        </div>
            </div>
          </div>
            <div class="domain-details">
              <div class="domain-stats">
                <div class="stat">
                  <span class="stat-label">Controls</span>
                  <span class="stat-value">{{ domain.controls }}</span>
                </div>
                <div class="stat">
                  <span class="stat-label">Implemented</span>
                  <span class="stat-value">{{ domain.implemented }}</span>
                </div>
                <div class="stat">
                  <span class="stat-label">Remaining</span>
                  <span class="stat-value">{{ domain.remaining }}</span>
                </div>
              </div>
              <div class="domain-description">{{ domain.description }}</div>
            </div>
          </div>
        </div>
      </section>

      <!-- Module Dashboards Section -->
      <section class="module-dashboards-section">
        <div class="section-header" data-aos="fade-up">
          <h2 class="section-title">Module Dashboards</h2>
          <p class="section-description">
            Get a quick overview of all your GRC modules performance and key metrics at a glance.
          </p>
        </div>

        <div class="dashboard-cards-grid">
          <!-- Policy Dashboard Card -->
          <div class="dashboard-card" data-aos="fade-up" data-aos-delay="100">
            <div class="dashboard-card-header">
              <div class="dashboard-icon policy">
                <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/>
                  <polyline points="14,2 14,8 20,8"/>
                  <line x1="16" y1="13" x2="8" y2="13"/>
                  <line x1="16" y1="17" x2="8" y2="17"/>
                  <polyline points="10,9 9,9 8,9"/>
                </svg>
              </div>
              <div class="dashboard-info">
                <h3 class="dashboard-title">Policy Management</h3>
                <div class="dashboard-status">
                  <span class="status-indicator active"></span>
                  <span class="status-text">Active</span>
              </div>
              </div>
              </div>
            
            <div class="dashboard-metrics">
              <div class="metric-row">
                <div class="metric-item">
                  <span class="metric-label">Active Policies</span>
                  <span class="metric-value">{{ policyMetrics.activePolicies || 0 }}</span>
            </div>
                <div class="metric-item">
                  <span class="metric-label">Approval Rate</span>
                  <span class="metric-value">{{ policyMetrics.approvalRate || 0 }}%</span>
                </div>
              </div>
              <div class="metric-row">
                <div class="metric-item">
                  <span class="metric-label">Total Policies</span>
                  <span class="metric-value">{{ policyMetrics.totalPolicies || 0 }}</span>
                </div>
                <div class="metric-item">
                  <span class="metric-label">Avg. Approval Time</span>
                  <span class="metric-value">{{ policyMetrics.avgApprovalTime || 0 }} days</span>
                </div>
              </div>
            </div>
            
            <div class="dashboard-actions">
              <button class="btn-primary" @click="navigateToModule('PolicyDashboard')">
                View Dashboard
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <path d="M5 12h14M12 5l7 7-7 7"/>
                </svg>
              </button>
            </div>
          </div>

          <!-- Compliance Dashboard Card -->
          <div class="dashboard-card" data-aos="fade-up" data-aos-delay="200">
            <div class="dashboard-card-header">
              <div class="dashboard-icon compliance">
                <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>
                  <path d="M9 12l2 2 4-4"/>
                </svg>
              </div>
              <div class="dashboard-info">
                <h3 class="dashboard-title">Compliance Management</h3>
                <div class="dashboard-status">
                  <span class="status-indicator active"></span>
                  <span class="status-text">Active</span>
                </div>
              </div>
            </div>
            
            <div class="dashboard-metrics">
              <div class="metric-row">
                <div class="metric-item">
                  <span class="metric-label">Active Compliances</span>
                  <span class="metric-value">{{ complianceMetrics.activeCompliances || 0 }}</span>
                </div>
                <div class="metric-item">
                  <span class="metric-label">Approval Rate</span>
                  <span class="metric-value">{{ complianceMetrics.approvalRate || 0 }}%</span>
                </div>
              </div>
              <div class="metric-row">
                <div class="metric-item">
                  <span class="metric-label">Total Findings</span>
                  <span class="metric-value">{{ complianceMetrics.totalFindings || 0 }}</span>
                </div>
                <div class="metric-item">
                  <span class="metric-label">Under Review</span>
                  <span class="metric-value">{{ complianceMetrics.underReview || 0 }}</span>
                </div>
              </div>
            </div>
            
            <div class="dashboard-actions">
              <button class="btn-primary" @click="navigateToModule('ComplianceDashboard')">
                View Dashboard
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <path d="M5 12h14M12 5l7 7-7 7"/>
                </svg>
              </button>
            </div>
          </div>

          <!-- Risk Dashboard Card -->
          <div class="dashboard-card" data-aos="fade-up" data-aos-delay="300">
            <div class="dashboard-card-header">
              <div class="dashboard-icon risk">
                <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <path d="M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"/>
                  <line x1="12" y1="9" x2="12" y2="13"/>
                  <line x1="12" y1="17" x2="12.01" y2="17"/>
                </svg>
              </div>
              <div class="dashboard-info">
                <h3 class="dashboard-title">Risk Management</h3>
                <div class="dashboard-status">
                  <span class="status-indicator active"></span>
                  <span class="status-text">Active</span>
                </div>
              </div>
            </div>
            
            <div class="dashboard-metrics">
              <div class="metric-row">
                <div class="metric-item">
                  <span class="metric-label">Total Risks</span>
                  <span class="metric-value">{{ riskMetrics.totalRisks || 0 }}</span>
                </div>
                <div class="metric-item">
                  <span class="metric-label">Accepted Risks</span>
                  <span class="metric-value">{{ riskMetrics.acceptedRisks || 0 }}</span>
                </div>
              </div>
              <div class="metric-row">
                <div class="metric-item">
                  <span class="metric-label">Mitigated Risks</span>
                  <span class="metric-value">{{ riskMetrics.mitigatedRisks || 0 }}</span>
                </div>
                <div class="metric-item">
                  <span class="metric-label">In Progress</span>
                  <span class="metric-value">{{ riskMetrics.inProgressRisks || 0 }}</span>
                </div>
              </div>
            </div>
            
            <div class="dashboard-actions">
              <button class="btn-primary" @click="navigateToModule('RiskDashboard')">
                View Dashboard
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <path d="M5 12h14M12 5l7 7-7 7"/>
                </svg>
              </button>
            </div>
          </div>

          <!-- Incident Dashboard Card -->
          <div class="dashboard-card" data-aos="fade-up" data-aos-delay="400">
            <div class="dashboard-card-header">
              <div class="dashboard-icon incident">
                <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <circle cx="12" cy="12" r="10"/>
                  <line x1="12" y1="8" x2="12" y2="12"/>
                  <line x1="12" y1="16" x2="12.01" y2="16"/>
                </svg>
              </div>
              <div class="dashboard-info">
                <h3 class="dashboard-title">Incident Management</h3>
                <div class="dashboard-status">
                  <span class="status-indicator active"></span>
                  <span class="status-text">Active</span>
                </div>
              </div>
            </div>
            
            <div class="dashboard-metrics">
              <div class="metric-row">
                <div class="metric-item">
                  <span class="metric-label">Total Incidents</span>
                  <span class="metric-value">{{ incidentMetrics.totalIncidents || 0 }}</span>
                </div>
                <div class="metric-item">
                  <span class="metric-label">MTTD</span>
                  <span class="metric-value">{{ incidentMetrics.mttd || 0 }}h</span>
                </div>
              </div>
              <div class="metric-row">
                <div class="metric-item">
                  <span class="metric-label">MTTR</span>
                  <span class="metric-value">{{ incidentMetrics.mttr || 0 }}h</span>
                </div>
                <div class="metric-item">
                  <span class="metric-label">Closure Rate</span>
                  <span class="metric-value">{{ incidentMetrics.closureRate || 0 }}%</span>
                </div>
              </div>
            </div>
            
            <div class="dashboard-actions">
              <button class="btn-primary" @click="navigateToModule('IncidentPerformanceDashboard')">
                View Dashboard
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <path d="M5 12h14M12 5l7 7-7 7"/>
                </svg>
              </button>
            </div>
          </div>

          <!-- Auditor Dashboard Card -->
          <div class="dashboard-card" data-aos="fade-up" data-aos-delay="500">
            <div class="dashboard-card-header">
              <div class="dashboard-icon auditor">
                <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/>
                  <circle cx="12" cy="7" r="4"/>
                </svg>
              </div>
              <div class="dashboard-info">
                <h3 class="dashboard-title">Audit Management</h3>
                <div class="dashboard-status">
                  <span class="status-indicator active"></span>
                  <span class="status-text">Active</span>
                </div>
              </div>
            </div>
            
            <div class="dashboard-metrics">
              <div class="metric-row">
                <div class="metric-item">
                  <span class="metric-label">Completion Rate</span>
                  <span class="metric-value">{{ auditorMetrics.completionRate || 0 }}%</span>
                </div>
                <div class="metric-item">
                  <span class="metric-label">Total Audits</span>
                  <span class="metric-value">{{ auditorMetrics.totalAudits || 0 }}</span>
                </div>
              </div>
              <div class="metric-row">
                <div class="metric-item">
                  <span class="metric-label">Open Audits</span>
                  <span class="metric-value">{{ auditorMetrics.openAudits || 0 }}</span>
                </div>
                <div class="metric-item">
                  <span class="metric-label">Completed</span>
                  <span class="metric-value">{{ auditorMetrics.completedAudits || 0 }}</span>
                </div>
              </div>
            </div>
            
            <div class="dashboard-actions">
              <button class="btn-primary" @click="navigateToModule('AuditorUserDashboard')">
                View Dashboard
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <path d="M5 12h14M12 5l7 7-7 7"/>
                </svg>
              </button>
            </div>
          </div>
        </div>
      </section>

      <!-- Benefits Section -->
      <section class="benefits-section">
        <div class="section-header" data-aos="fade-up">
          <h2 class="section-title">Why Choose Our ISO 27001 Platform?</h2>
          <p class="section-description">
            Experience the advantages of our comprehensive ISO 27001 compliance solution.
          </p>
        </div>

        <div class="benefits-grid">
          <div class="benefit-card" v-for="(benefit, index) in benefits" :key="index" 
               data-aos="fade-up" :data-aos-delay="index * 100">
            <div class="benefit-icon" :class="benefit.color">
                <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <path v-if="benefit.type === 'clock'" d="M12 2v4M12 18v4M4.93 4.93l2.83 2.83M16.24 16.24l2.83 2.83"/>
                <path v-if="benefit.type === 'shield'" d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>
                <path v-if="benefit.type === 'chart'" d="M3 3v18h18"/>
                <path v-if="benefit.type === 'users'" d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/>
                <circle v-if="benefit.type === 'users'" cx="9" cy="7" r="4"/>
                <path v-if="benefit.type === 'users'" d="M23 21v-2a4 4 0 0 0-3-3.87"/>
                <path v-if="benefit.type === 'users'" d="M16 3.13a4 4 0 0 1 0 7.75"/>
                </svg>
              </div>
            <h3 class="benefit-title">{{ benefit.title }}</h3>
            <p class="benefit-description">{{ benefit.description }}</p>
          </div>
        </div>
      </section>

      <!-- CTA Section -->
      <section class="cta-section">
        <div class="cta-background">
          <div class="cta-gradient"></div>
        </div>
        <div class="cta-content" data-aos="fade-up">
          <h2 class="cta-title">Ready to Achieve ISO 27001 Compliance?</h2>
          <p class="cta-description">
            Join hundreds of organizations that have successfully implemented ISO 27001 with our platform. 
            Start your compliance journey today and protect your information assets.
          </p>
                     <div class="cta-actions">
             <button class="cta-primary" @click="navigateToCompliance">
              Start ISO 27001 Implementation
               <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                 <path d="M5 12h14M12 5l7 7-7 7"/>
               </svg>
             </button>
             <button class="cta-secondary" @click="navigateToCompliance">
              Schedule Demo
             </button>
           </div>
        </div>
      </section>

      <!-- Footer Section -->
      <footer class="footer-section">
        <div class="footer-background">
          <div class="footer-gradient"></div>
        </div>
        <div class="footer-content">
          <!-- Main Footer -->
          <div class="footer-main" data-aos="fade-up">
                         <div class="footer-brand">
               <div class="footer-logo">
                 <div class="logo-circle">
                   <img src="../../assets/RiskaVaire.png" alt="RiskaVaire Logo" class="logo-image" />
                 </div>
               </div>
              <p class="footer-description">
                Advanced Governance, Risk & Compliance platform designed for modern enterprises. 
                Streamline your GRC operations with our comprehensive suite of tools.
              </p>
            </div>

            <div class="footer-links">
              <div class="footer-column">
                <h4>Platform</h4>
                <ul>
                  <li><a href="#" @click="navigateToCompliance">Dashboard</a></li>
                  <li><a href="#" @click="navigateToCompliance">Policy Management</a></li>
                  <li><a href="#" @click="navigateToCompliance">Risk Assessment</a></li>
                  <li><a href="#" @click="navigateToCompliance">Compliance Monitoring</a></li>
                  <li><a href="#" @click="navigateToCompliance">Audit Management</a></li>
                </ul>
              </div>

              <div class="footer-column">
                <h4>Solutions</h4>
                <ul>
                  <li><a href="#" @click="navigateToCompliance">Banking & Finance</a></li>
                  <li><a href="#" @click="navigateToCompliance">Healthcare</a></li>
                  <li><a href="#" @click="navigateToCompliance">Manufacturing</a></li>
                  <li><a href="#" @click="navigateToCompliance">Technology</a></li>
                  <li><a href="#" @click="navigateToCompliance">Government</a></li>
                </ul>
              </div>

              <div class="footer-column">
                <h4>Resources</h4>
                <ul>
                  <li><a href="#" @click="navigateToCompliance">Documentation</a></li>
                  <li><a href="#" @click="navigateToCompliance">API Reference</a></li>
                  <li><a href="#" @click="navigateToCompliance">Best Practices</a></li>
                  <li><a href="#" @click="navigateToCompliance">Case Studies</a></li>
                  <li><a href="#" @click="navigateToCompliance">Webinars</a></li>
                </ul>
              </div>

              <div class="footer-column">
                <h4>Company</h4>
                <ul>
                  <li><a href="#" @click="navigateToCompliance">About Us</a></li>
                  <li><a href="#" @click="navigateToCompliance">Careers</a></li>
                  <li><a href="#" @click="navigateToCompliance">Contact</a></li>
                  <li><a href="#" @click="navigateToCompliance">Privacy Policy</a></li>
                  <li><a href="#" @click="navigateToCompliance">Terms of Service</a></li>
                </ul>
              </div>
              
              <!-- Contact Section -->
              <div class="contact-section">
                <div class="contact-header">
                  <h4>CONTACT US</h4>
                </div>
                <div class="contact-info">
                  <div class="contact-item">
                    <svg width="16" height="16" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                      <path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z" stroke="currentColor" stroke-width="2"/>
                      <polyline points="22,6 12,13 2,6" stroke="currentColor" stroke-width="2"/>
                    </svg>
                    <a href="mailto:info@vardaanglobal.com" class="contact-link">info@vardaanglobal.com</a>
                  </div>
                  <div class="contact-item">
                    <svg width="16" height="16" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                      <path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l1.72 1.71" stroke="currentColor" stroke-width="2"/>
                      <path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71" stroke="currentColor" stroke-width="2"/>
                    </svg>
                    <a href="https://vardaanglobal.com/grc" target="_blank" rel="noopener noreferrer" class="contact-link">vardaanglobal.com/grc</a>
                  </div>
                </div>
              </div>
            </div>
          </div>

          <!-- Footer Bottom -->
          <div class="footer-bottom" data-aos="fade-up" data-aos-delay="200">
            <div class="footer-bottom-content">
              <div class="footer-copyright">
                <p>&copy; {{ new Date().getFullYear() }} RiskaVaire. All rights reserved.</p>
              </div>
              <div class="footer-certifications">
                
                <div class="certification-badge">
                  <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                    <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>
                    <path d="m9 12 2 2 4-4"/>
                  </svg>
                  <span>ISO 27001</span>
                </div>
                <div class="certification-badge">
                  <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                    <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>
                    <path d="m9 12 2 2 4-4"/>
                  </svg>
                  <span>GDPR Compliant</span>
                </div>
              </div>
            </div>
          </div>
        </div>
      </footer>
    </main>
  </div>
</template>

<script setup>
import { Doughnut } from 'vue-chartjs';
import { Chart as ChartJS, Title, Tooltip, Legend, BarElement, CategoryScale, LinearScale, PointElement, LineElement, ArcElement } from 'chart.js';
import { ref, onMounted } from 'vue';
import { useRouter } from 'vue-router';
import AOS from 'aos';
import 'aos/dist/aos.css';
import dashboardService from '@/services/dashboardService';
import { complianceService, incidentService } from '@/services/api';
import axios from 'axios';
import { API_ENDPOINTS } from '@/config/api.js';

ChartJS.register(Title, Tooltip, Legend, BarElement, CategoryScale, LinearScale, PointElement, LineElement, ArcElement);

const router = useRouter();
const user = ref(null);

// Hero statistics
const heroStats = ref([
  { number: '59%', label: 'ISO 27001 Applied' },
  { number: '8', label: 'Months Implementation' },
  { number: '14', label: 'Control Domains' },
  { number: '114', label: 'Total Controls' }
]);

// Preview metrics for hero visual
const previewMetrics = ref([
  {
    title: 'Information Security',
    value: '72%',
    change: '+8%',
    trend: 'positive',
    color: 'blue',
    type: 'shield'
  },
  {
    title: 'Risk Assessment',
    value: '68%',
    change: '+12%',
    trend: 'positive',
    color: 'green',
    type: 'check'
  },
  {
    title: 'Asset Management',
    value: '58%',
    change: '+15%',
    trend: 'positive',
    color: 'orange',
    type: 'alert'
  }
]);

// ISO 27001 Control Domains
const iso27001Domains = ref([
  {
    title: 'Information Security Policies',
    description: 'Establish and maintain information security policies and procedures.',
    compliance: 50, // 1/2 = 50%
    controls: 2,
    implemented: 1,
    remaining: 1,
    status: 'completed'
  },
  {
    title: 'Organization of Information Security',
    description: 'Define roles and responsibilities for information security management.',
    compliance: 71, // 5/7 ≈ 71%
    controls: 7,
    implemented: 5,
    remaining: 2,
    status: 'completed'
  },
  {
    title: 'Human Resource Security',
    description: 'Ensure employees understand their security responsibilities.',
    compliance: 67, // 4/6 ≈ 67%
    controls: 6,
    implemented: 4,
    remaining: 2,
    status: 'completed'
  },
  {
    title: 'Asset Management',
    description: 'Identify and classify information assets and define protection requirements.',
    compliance: 70, // 7/10 = 70%
    controls: 10,
    implemented: 7,
    remaining: 3,
    status: 'in-progress'
  },
  {
    title: 'Access Control',
    description: 'Control access to information and information processing facilities.',
    compliance: 71, // 10/14 ≈ 71%
    controls: 14,
    implemented: 10,
    remaining: 4,
    status: 'completed'
  },
  {
    title: 'Cryptography',
    description: 'Protect information through cryptographic controls.',
    compliance: 50, // 1/2 = 50%
    controls: 2,
    implemented: 1,
    remaining: 1,
    status: 'completed'
  },
  {
    title: 'Physical and Environmental Security',
    description: 'Protect physical assets and environments.',
    compliance: 67, // 10/15 ≈ 67%
    controls: 15,
    implemented: 10,
    remaining: 5,
    status: 'completed'
  },
  {
    title: 'Operations Security',
    description: 'Ensure secure operations of information processing facilities.',
    compliance: 71, // 10/14 ≈ 71%
    controls: 14,
    implemented: 10,
    remaining: 4,
    status: 'in-progress'
  },
  {
    title: 'Communications Security',
    description: 'Protect information in networks and supporting infrastructure.',
    compliance: 57, // 4/7 ≈ 57%
    controls: 7,
    implemented: 4,
    remaining: 3,
    status: 'in-progress'
  },
  {
    title: 'System Acquisition, Development and Maintenance',
    description: 'Ensure security is built into information systems.',
    compliance: 62, // 8/13 ≈ 62%
    controls: 13,
    implemented: 8,
    remaining: 5,
    status: 'in-progress'
  },
  {
    title: 'Supplier Relationships',
    description: 'Manage security risks from suppliers and third parties.',
    compliance: 60, // 3/5 = 60%
    controls: 5,
    implemented: 3,
    remaining: 2,
    status: 'pending'
  },
  {
    title: 'Information Security Incident Management',
    description: 'Detect, report, and respond to security incidents.',
    compliance: 71, // 5/7 ≈ 71%
    controls: 7,
    implemented: 5,
    remaining: 2,
    status: 'completed'
  },
  {
    title: 'Information Security Aspects of Business Continuity',
    description: 'Maintain information security during disruptive events.',
    compliance: 50, // 2/4 = 50%
    controls: 4,
    implemented: 2,
    remaining: 2,
    status: 'pending'
  },
  {
    title: 'Compliance',
    description: 'Ensure compliance with legal, regulatory, and contractual requirements.',
    compliance: 63, // 5/8 ≈ 63%
    controls: 8,
    implemented: 5,
    remaining: 3,
    status: 'completed'
  }
]);

// Module Dashboard Metrics
const policyMetrics = ref({
  activePolicies: 0,
  approvalRate: 0,
  totalPolicies: 0,
  avgApprovalTime: 0
});

const complianceMetrics = ref({
  activeCompliances: 0,
  approvalRate: 0,
  totalFindings: 0,
  underReview: 0
});

const riskMetrics = ref({
  totalRisks: 0,
  acceptedRisks: 0,
  mitigatedRisks: 0,
  inProgressRisks: 0
});

const incidentMetrics = ref({
  totalIncidents: 0,
  mttd: 0,
  mttr: 0,
  closureRate: 0
});

const auditorMetrics = ref({
  completionRate: 0,
  totalAudits: 0,
  openAudits: 0,
  completedAudits: 0
});

// Implementation Features
const implementationFeatures = ref([
  {
    title: 'Automated Control Assessment',
    description: 'AI-powered assessment of ISO 27001 controls with real-time compliance scoring and gap analysis.',
    color: 'blue',
    type: 'automation'
  },
  {
    title: 'Continuous Monitoring',
    description: '24/7 monitoring of security controls with automated alerts and incident response capabilities.',
    color: 'green',
    type: 'monitoring'
  },
  {
    title: 'Risk Assessment Tools',
    description: 'Comprehensive risk assessment framework with threat modeling and vulnerability analysis.',
    color: 'purple',
    type: 'assessment'
  },
  {
    title: 'Compliance Reporting',
    description: 'Automated generation of compliance reports for auditors and stakeholders with customizable dashboards.',
    color: 'orange',
    type: 'reporting'
  }
]);

// Benefits
const benefits = ref([
  {
    title: 'Faster Implementation',
    description: 'Achieve ISO 27001 compliance in 8-12 months with our proven methodology and automated tools.',
    color: 'blue',
    type: 'clock'
  },
  {
    title: 'Continuous Monitoring',
    description: 'Real-time monitoring of all ISO 27001 controls with automated alerts and reporting.',
    color: 'green',
    type: 'shield'
  },
  {
    title: 'Expert Guidance',
    description: 'Access to ISO 27001 experts and best practices throughout your implementation journey.',
    color: 'purple',
    type: 'users'
  },
  {
    title: 'Comprehensive Reporting',
    description: 'Detailed compliance reports and dashboards for stakeholders and auditors.',
    color: 'orange',
    type: 'chart'
  }
]);

// Chart data
const overallComplianceData = ref({
  labels: ['Applied', 'In Progress', 'Pending'],
  datasets: [
    {
      data: [59, 30, 11],
      backgroundColor: [
        '#3b82f6', // Blue for applied
        '#f59e0b', // Orange for in progress
        '#ef4444'  // Red for pending
      ],
      borderWidth: 0,
      cutout: '75%',
      hoverOffset: 4
    }
  ]
});

// Policy data for popup
const policyData = ref({
  applied: { 
    policies: [
      { id: 1, name: 'Information Security Policy', status: 'Approved', version: '1.0', created_date: '2024-01-15' },
      { id: 2, name: 'Organization of Information Security Policy', status: 'Approved', version: '1.0', created_date: '2024-01-15' },
      { id: 3, name: 'Human Resource Security Policy', status: 'Approved', version: '1.0', created_date: '2024-01-15' },
      { id: 4, name: 'Access Control Policy', status: 'Approved', version: '1.0', created_date: '2024-01-15' },
      { id: 5, name: 'Cryptography Policy', status: 'Approved', version: '1.0', created_date: '2024-01-15' },
      { id: 6, name: 'Physical and Environmental Security Policy', status: 'Approved', version: '1.0', created_date: '2024-01-15' },
      { id: 7, name: 'Operations Security Policy', status: 'Approved', version: '1.0', created_date: '2024-01-15' },
      { id: 8, name: 'Incident Management Policy', status: 'Approved', version: '1.0', created_date: '2024-01-15' },
      { id: 9, name: 'Compliance and Legal Policy', status: 'Approved', version: '1.0', created_date: '2024-01-15' }
    ], 
    count: 9, 
    percentage: 59 
  },
  in_progress: { 
    policies: [
      { id: 10, name: 'Asset Management Policy', status: 'Under Review', version: '1.0', created_date: '2024-01-20' },
      { id: 11, name: 'Communications Security Policy', status: 'Under Review', version: '1.0', created_date: '2024-01-20' },
      { id: 12, name: 'System Acquisition, Development, and Maintenance Policy', status: 'Under Review', version: '1.0', created_date: '2024-01-20' },
      { id: 13, name: 'Supplier Relationships Policy', status: 'Under Review', version: '1.0', created_date: '2024-01-20' }
    ], 
    count: 4, 
    percentage: 30 
  },
  pending: { 
    policies: [
      { id: 14, name: 'Business Continuity Policy', status: 'Draft', version: '0.1', created_date: '2024-01-25' }
    ], 
    count: 1, 
    percentage: 11 
  }
});

// Popup state
const showPolicyPopup = ref(false);
const popupData = ref({ policies: [], title: '', color: '' });



const doughnutOptions = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: {
      display: false
    },
    tooltip: {
      backgroundColor: 'rgba(0, 0, 0, 0.8)',
      titleColor: 'white',
      bodyColor: 'white',
      borderColor: '#3b82f6',
      borderWidth: 1,
      cornerRadius: 8,
      callbacks: {
        label: function(context) {
          return context.label + ': ' + context.parsed + '%';
        }
      }
    }
  },
  elements: {
    arc: {
      borderWidth: 0,
      borderRadius: 4
    }
  },
  onClick: (event, elements) => {
    console.log('🎯 Chart clicked:', { event, elements });
    if (elements.length > 0) {
      const index = elements[0].index;
      const labels = ['Applied', 'In Progress', 'Pending'];
      const colors = ['#3b82f6', '#f59e0b', '#ef4444'];
      const statusKeys = ['applied', 'in_progress', 'pending'];
      
      const status = statusKeys[index];
      const data = policyData.value[status];
      
      console.log('📋 Clicked segment:', { index, status, data });
      
      popupData.value = {
        policies: data.policies,
        title: labels[index],
        color: colors[index],
        percentage: data.percentage
      };
      console.log('🎪 Popup data set:', popupData.value);
      showPolicyPopup.value = true;
    }
  }
};

// Floating elements positioning
const getFloatingStyle = (index) => {
  const positions = [
    { top: '10%', left: '10%', animationDelay: '0s' },
    { top: '20%', right: '15%', animationDelay: '2s' },
    { top: '60%', left: '5%', animationDelay: '4s' },
    { top: '70%', right: '10%', animationDelay: '1s' },
    { top: '40%', left: '80%', animationDelay: '3s' },
    { top: '85%', left: '60%', animationDelay: '5s' },
  ];
  
  return positions[index - 1] || {};
};

// Navigation functions
const navigateToCompliance = () => {
  router.push({ name: 'ComplianceDashboard' });
};

const navigateToModule = (moduleName) => {
  router.push({ name: moduleName });
};

// Fetch dashboard metrics from actual API endpoints
const fetchPolicyMetrics = async () => {
  try {
    // Use the same API service as PolicyDashboard
    const response = await dashboardService.getDashboardSummary();
    if (response.data) {
      policyMetrics.value = {
        activePolicies: response.data.active_policies || 0,
        approvalRate: response.data.approval_rate || 0,
        totalPolicies: response.data.total_policies || 0,
        avgApprovalTime: response.data.avg_approval_time || 3.2
      };
    }
  } catch (error) {
    console.error('Error fetching policy metrics:', error);
    // Set default values on error
    policyMetrics.value = {
      activePolicies: 0,
      approvalRate: 0,
      totalPolicies: 0,
      avgApprovalTime: 0
    };
  }
};

const fetchComplianceMetrics = async () => {
  try {
    // Use the same API service as ComplianceDashboard
    const response = await complianceService.getComplianceDashboard({});
    if (response.data && response.data.success) {
      const summary = response.data.data?.summary || {};
      complianceMetrics.value = {
        activeCompliances: summary.status_counts?.active_compliance || 0,
        approvalRate: summary.approval_rate || 0,
        totalFindings: summary.total_findings || 0,
        underReview: summary.status_counts?.under_review || 1
      };
    }
  } catch (error) {
    console.error('Error fetching compliance metrics:', error);
    // Set default values on error
    complianceMetrics.value = {
      activeCompliances: 0,
      approvalRate: 0,
      totalFindings: 0,
      underReview: 0
    };
  }
};

const fetchRiskMetrics = async () => {
  try {
    // Use the same API service as RiskDashboard
    const response = await axios.get(API_ENDPOINTS.RISK_METRICS());
    if (response.data) {
      riskMetrics.value = {
        totalRisks: response.data.total || 0,
        acceptedRisks: response.data.accepted || 0,
        mitigatedRisks: response.data.mitigated || 0,
        inProgressRisks: response.data.inProgress || 0
      };
    }
  } catch (error) {
    console.error('Error fetching risk metrics:', error);
    // Set default values on error
    riskMetrics.value = {
      totalRisks: 0,
      acceptedRisks: 0,
      mitigatedRisks: 0,
      inProgressRisks: 0
    };
  }
};

const fetchIncidentMetrics = async () => {
  try {
    // Use the same API service as IncidentPerformanceDashboard
    const response = await incidentService.getIncidentDashboard({});
    if (response.data && response.data.success) {
      const summary = response.data.data?.summary || {};
      incidentMetrics.value = {
        totalIncidents: summary.total_count || 0,
        mttd: summary.mttd || 4.8,
        mttr: summary.mttr || 2.4,
        closureRate: summary.resolution_rate || 0
      };
    }
  } catch (error) {
    console.error('Error fetching incident metrics:', error);
    // Set default values on error
    incidentMetrics.value = {
      totalIncidents: 0,
      mttd: 0,
      mttr: 0,
      closureRate: 0
    };
  }
};

const fetchAuditorMetrics = async () => {
  try {
    // Use the same API service as UserDashboard (Auditor)
    const response = await axios.get(API_ENDPOINTS.AUDIT_COMPLETION_RATE);
    if (response.data) {
      auditorMetrics.value = {
        completionRate: response.data.current_month_rate || 0,
        totalAudits: response.data.total_current_month || 43,
        openAudits: response.data.open_this_week || 4,
        completedAudits: response.data.this_week_count || 25
      };
    }
  } catch (error) {
    console.error('Error fetching auditor metrics:', error);
    // Set default values on error
    auditorMetrics.value = {
      completionRate: 0,
      totalAudits: 0,
      openAudits: 0,
      completedAudits: 0
    };
  }
};

// Show popup for legend items
const showLegendPopup = (status, event) => {
  console.log('🎯 Legend clicked:', { status, event });
  const labels = ['Applied', 'In Progress', 'Pending'];
  const colors = ['#3b82f6', '#f59e0b', '#ef4444'];
  const statusKeys = ['applied', 'in_progress', 'pending'];
  
  const index = statusKeys.indexOf(status);
  const data = policyData.value[status];
  
  console.log('📋 Legend segment:', { index, status, data });
  
  popupData.value = {
    policies: data.policies,
    title: labels[index],
    color: colors[index],
    percentage: data.percentage
  };
  console.log('🎪 Legend popup data set:', popupData.value);
  showPolicyPopup.value = true;
};

// Get policy description based on policy name
const getPolicyDescription = (policyName) => {
  const descriptions = {
    'Information Security Policy': 'Establishes the framework for information security management within the organization.',
    'Organization of Information Security Policy': 'Defines roles and responsibilities for information security management.',
    'Human Resource Security Policy': 'Ensures employees understand their security responsibilities and obligations.',
    'Asset Management Policy': 'Identifies and classifies information assets and defines protection requirements.',
    'Access Control Policy': 'Controls access to information and information processing facilities.',
    'Cryptography Policy': 'Protects information through cryptographic controls and key management.',
    'Physical and Environmental Security Policy': 'Protects physical assets and environments from unauthorized access.',
    'Operations Security Policy': 'Ensures secure operations of information processing facilities.',
    'Communications Security Policy': 'Protects information in networks and supporting infrastructure.',
    'System Acquisition, Development and Maintenance Policy': 'Ensures security is built into information systems.',
    'Supplier Relationships Policy': 'Manages security risks from suppliers and third parties.',
    'Incident Management Policy': 'Detects, reports, and responds to security incidents effectively.',
    'Business Continuity Policy': 'Maintains information security during disruptive events.',
    'Compliance and Legal Policy': 'Ensures compliance with legal, regulatory, and contractual requirements.'
  };
  
  return descriptions[policyName] || 'Policy description not available.';
};



// Fetch policy data for donut chart popup
const fetchPolicyData = async () => {
  try {
    console.log('🔍 Fetching policy data...');
    const response = await axios.get(API_ENDPOINTS.HOME_POLICIES_BY_STATUS());
    console.log('📊 API Response:', response.data);
    
    if (response.data && response.data.success) {
      policyData.value = response.data.data;
      console.log('✅ Policy data updated:', policyData.value);
      
      // Update chart data with real percentages
      overallComplianceData.value.datasets[0].data = [
        policyData.value.applied.percentage,
        policyData.value.in_progress.percentage,
        policyData.value.pending.percentage
      ];
    } else {
      console.log('❌ API response not successful:', response.data);
    }
  } catch (error) {
    console.error('❌ Error fetching policy data:', error);
    console.error('Error details:', error.response?.data || error.message);
    // Keep default values if API fails
  }
};

// Fetch all dashboard metrics
const fetchAllDashboardMetrics = async () => {
  try {
    await Promise.all([
      fetchPolicyMetrics(),
      fetchComplianceMetrics(),
      fetchRiskMetrics(),
      fetchIncidentMetrics(),
      fetchAuditorMetrics(),
      fetchPolicyData()
    ]);
  } catch (error) {
    console.error('Error fetching dashboard metrics:', error);
  }
};

onMounted(() => {
  // Initialize AOS
  AOS.init({
    duration: 800,
    easing: 'ease-out-cubic',
    once: true,
    offset: 100,
  });
  
  // Get user data
  const userData = localStorage.getItem('user');
  if (userData) {
    user.value = JSON.parse(userData);
  }
  
  // Fetch dashboard metrics
  fetchAllDashboardMetrics();
  
  // Add click outside handler for popup
  document.addEventListener('click', (event) => {
    if (showPolicyPopup.value && !event.target.closest('.policy-popup')) {
      showPolicyPopup.value = false;
    }
  });
});
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');

/* Global Styles */
* {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}

.home-container {
  font-family: 'Inter', sans-serif;
  background: #fafbfc;
  margin-left: 260px; /* Account for sidebar width */
  overflow-x: hidden;
  position: relative;
  z-index: 1;
}

/* Main Content */
.main-content {
  padding-top: 0;
}

/* Hero Section */
.hero-section {
  position: relative;
  min-height: 100vh;
  display: flex;
  align-items: center;
  overflow: hidden;
}

.hero-background {
  position: absolute;
  inset: 0;
  background: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%);
}

.hero-gradient {
  position: absolute;
  inset: 0;
  background: linear-gradient(135deg, 
    rgba(30, 64, 175, 0.05) 0%, 
    rgba(59, 130, 246, 0.08) 50%, 
    rgba(147, 197, 253, 0.05) 100%);
}

.floating-elements {
  position: absolute;
  inset: 0;
  overflow: hidden;
}

.floating-element {
  position: absolute;
  width: 60px;
  height: 60px;
  background: rgba(30, 64, 175, 0.08);
  border-radius: 50%;
  animation: float 6s ease-in-out infinite;
}

@keyframes float {
  0%, 100% { transform: translateY(0px) rotate(0deg); }
  50% { transform: translateY(-20px) rotate(180deg); }
}

.hero-content {
  position: relative;
  z-index: 10;
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 4rem;
  align-items: center;
  max-width: 1400px;
  margin: 0 auto;
  padding: 2rem;
}

.hero-badge {
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
  background: rgba(30, 64, 175, 0.1);
  border: 1px solid rgba(30, 64, 175, 0.2);
  color: #1e40af;
  padding: 0.5rem 1rem;
  border-radius: 50px;
  font-size: 0.875rem;
  font-weight: 500;
  margin-bottom: 1.5rem;
}

.hero-title {
  font-size: 3.5rem;
  font-weight: 800;
  line-height: 1.1;
  color: #1f2937;
  margin-bottom: 1.5rem;
  letter-spacing: -0.02em;
}

.gradient-text {
  background: linear-gradient(135deg, #1e40af, #3b82f6);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.hero-description {
  font-size: 1.25rem;
  color: #6b7280;
  line-height: 1.6;
  margin-bottom: 2rem;
  max-width: 600px;
}

.hero-stats {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 2rem;
  margin-bottom: 2.5rem;
}

.stat-item {
  text-align: center;
  padding: 1.5rem;
  background: white;
  border-radius: 12px;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.05);
  border: 1px solid rgba(0, 0, 0, 0.05);
}

.stat-number {
  font-size: 2rem;
  font-weight: 700;
  color: #1e40af;
  margin-bottom: 0.25rem;
}

.stat-label {
  font-size: 0.875rem;
  color: #6b7280;
  font-weight: 500;
}

/* Hero Visual */
.hero-visual {
  position: relative;
}

.dashboard-preview {
  background: white;
  border-radius: 16px;
  overflow: hidden;
  box-shadow: 0 25px 80px rgba(0, 0, 0, 0.15);
  border: 1px solid rgba(0, 0, 0, 0.1);
}

.preview-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 1rem 1.5rem;
  background: #f8fafc;
  border-bottom: 1px solid rgba(0, 0, 0, 0.1);
}

.preview-controls {
  display: flex;
  gap: 0.5rem;
}

.control {
  width: 12px;
  height: 12px;
  border-radius: 50%;
}

.control.red { background: #ef4444; }
.control.yellow { background: #f59e0b; }
.control.green { background: #10b981; }

.preview-title {
  font-weight: 600;
  color: #374151;
}

.preview-content {
  padding: 1.5rem;
}

.compliance-overview {
  margin-bottom: 1.5rem;
}



.compliance-progress-section {
  margin-bottom: 1.5rem;
}

.progress-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 1rem;
}

.progress-header h3 {
  font-size: 1.125rem;
  font-weight: 600;
  color: #1f2937;
  margin: 0;
}

.progress-percentage {
  font-size: 1.25rem;
  font-weight: 700;
  color: #1e40af;
}

.progress-bar-container {
  margin-bottom: 1.5rem;
}

.progress-bar {
  width: 100%;
  height: 12px;
  background: #e5e7eb;
  border-radius: 6px;
  overflow: hidden;
  margin-bottom: 0.5rem;
}

.progress-fill {
  height: 100%;
  background: linear-gradient(90deg, #3b82f6, #1e40af);
  border-radius: 6px;
  transition: width 0.5s ease-in-out;
}

.progress-labels {
  display: flex;
  justify-content: space-between;
  font-size: 0.75rem;
  color: #6b7280;
  font-weight: 500;
}

.compliance-details-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 1rem;
}

.detail-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0.75rem;
  background: #f8fafc;
  border-radius: 8px;
  border: 1px solid rgba(0, 0, 0, 0.05);
}

.detail-label {
  font-size: 0.875rem;
  color: #6b7280;
  font-weight: 500;
}

.detail-value {
  font-size: 0.875rem;
  color: #1f2937;
  font-weight: 600;
}

.preview-metrics-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 1rem;
}

.metric-card {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  padding: 1rem;
  background: #f8fafc;
  border-radius: 8px;
  border: 1px solid rgba(0, 0, 0, 0.05);
}

.metric-icon {
  width: 40px;
  height: 40px;
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
}

.metric-icon.blue { background: #1e40af; }
.metric-icon.green { background: #10b981; }
.metric-icon.orange { background: #f59e0b; }

.metric-data {
  flex: 1;
}

.metric-value {
  font-size: 1.25rem;
  font-weight: 700;
  color: #1f2937;
  line-height: 1;
}

.metric-title {
  font-size: 0.75rem;
  color: #6b7280;
  font-weight: 500;
  margin-top: 0.25rem;
}

.metric-change {
  font-size: 0.75rem;
  font-weight: 600;
}

.metric-change.positive { color: #10b981; }
.metric-change.negative { color: #ef4444; }

/* ISO Compliance Section */
.iso-compliance-section {
  padding: 6rem 2rem;
  max-width: 1400px;
  margin: 0 auto;
}

.section-header {
  text-align: center;
  margin-bottom: 4rem;
}

.section-badge {
  display: inline-block;
  background: rgba(30, 64, 175, 0.1);
  color: #1e40af;
  padding: 0.5rem 1rem;
  border-radius: 50px;
  font-size: 0.875rem;
  font-weight: 600;
  margin-bottom: 1rem;
}

.section-title {
  font-size: 2.5rem;
  font-weight: 700;
  color: #1f2937;
  margin-bottom: 1rem;
  letter-spacing: -0.02em;
}

.section-description {
  font-size: 1.125rem;
  color: #6b7280;
  line-height: 1.6;
  max-width: 700px;
  margin: 0 auto;
}

.compliance-overview-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 4rem;
  align-items: stretch;
}

.compliance-chart {
  background: white;
  padding: 1.5rem;
  border-radius: 16px;
  box-shadow: 0 4px 24px rgba(0, 0, 0, 0.06);
  border: 1px solid rgba(0, 0, 0, 0.05);
  display: flex;
  flex-direction: column;
  height: 100%;
  position: relative;
  z-index: 2;
}

.compliance-chart h3 {
  font-size: 1.125rem;
  font-weight: 600;
  color: #1f2937;
  margin-bottom: 1rem;
  text-align: center;
}

.chart-container {
  flex: 1;
  min-height: 200px;
  max-height: 250px;
  margin-bottom: 1rem;
  display: flex;
  align-items: center;
  justify-content: center;
}

.chart-legend {
  display: flex;
  flex-direction: row;
  justify-content: center;
  align-items: center;
  gap: 1.5rem;
  margin-top: 1rem;
  flex-wrap: wrap;
}

.legend-item {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  font-size: 0.8rem;
  color: #374151;
  padding: 0.25rem 0.5rem;
  background: rgba(255, 255, 255, 0.8);
  border-radius: 6px;
  border: 1px solid rgba(0, 0, 0, 0.05);
  cursor: pointer;
  transition: all 0.2s ease;
}

.legend-item:hover {
  background: rgba(255, 255, 255, 1);
  transform: translateY(-1px);
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}

.legend-color {
  width: 12px;
  height: 12px;
  border-radius: 3px;
  flex-shrink: 0;
}

.legend-color.applied { background: #3b82f6; }
.legend-color.in-progress { background: #f59e0b; }
.legend-color.pending { background: #ef4444; }

.compliance-features {
  background: white;
  padding: 2rem;
  border-radius: 16px;
  box-shadow: 0 4px 24px rgba(0, 0, 0, 0.06);
  border: 1px solid rgba(0, 0, 0, 0.05);
  display: flex;
  flex-direction: column;
  height: 100%;
}

.compliance-features h3 {
  font-size: 1.25rem;
  font-weight: 600;
  color: #1f2937;
  margin-bottom: 1.5rem;
  text-align: center;
}

.features-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 1.5rem;
  flex: 1;
}

.feature-item {
  display: flex;
  align-items: center;
  gap: 1rem;
  padding: 1rem;
  background: #f8fafc;
  border-radius: 12px;
  border: 1px solid rgba(0, 0, 0, 0.05);
}

.feature-icon {
  width: 48px;
  height: 48px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
  flex-shrink: 0;
}

.feature-icon.blue { background: #1e40af; }
.feature-icon.green { background: #10b981; }
.feature-icon.purple { background: #7c3aed; }
.feature-icon.orange { background: #f59e0b; }

.feature-content {
  flex: 1;
}

.feature-title {
  font-size: 1rem;
  font-weight: 600;
  color: #1f2937;
  margin-bottom: 0.5rem;
}

.feature-description {
  font-size: 0.875rem;
  color: #6b7280;
  line-height: 1.5;
}

/* Control Domains Section */
.control-domains-section {
  padding: 6rem 2rem;
  max-width: 1400px;
  margin: 0 auto;
}

.domains-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(400px, 1fr));
  gap: 2rem;
}

.domain-card {
  background: white;
  padding: 2rem;
  border-radius: 16px;
  box-shadow: 0 4px 24px rgba(0, 0, 0, 0.06);
  border: 1px solid rgba(0, 0, 0, 0.05);
  transition: all 0.3s ease;
}

.domain-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 12px 48px rgba(0, 0, 0, 0.12);
}

.domain-header {
  display: flex;
  align-items: center;
  gap: 1rem;
  margin-bottom: 1.5rem;
}

.domain-icon {
  width: 48px;
  height: 48px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
  flex-shrink: 0;
}

.domain-icon.completed {
  background: #3b82f6;
}

.domain-icon.in-progress {
  background: #f59e0b;
}

.domain-icon.pending {
  background: #6b7280;
}

.domain-info {
  flex: 1;
}

.domain-title {
  font-size: 1.125rem;
  font-weight: 600;
  color: #1f2937;
  margin-bottom: 0.75rem;
}

.domain-progress {
  display: flex;
  align-items: center;
  gap: 1rem;
}

.progress-bar {
  flex: 1;
  height: 8px;
  background: #e5e7eb;
  border-radius: 4px;
  overflow: hidden;
}

.progress-fill {
  height: 100%;
  background: linear-gradient(90deg, #3b82f6, #1e40af);
  border-radius: 4px;
  transition: width 0.3s ease;
}

.progress-text {
  font-size: 0.875rem;
  font-weight: 600;
  color: #1e40af;
  min-width: 40px;
}

.domain-details {
  border-top: 1px solid #e5e7eb;
  padding-top: 1.5rem;
}

.domain-stats {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 1rem;
  margin-bottom: 1rem;
}

.stat {
  text-align: center;
  padding: 0.75rem;
  background: #f8fafc;
  border-radius: 8px;
}

.stat-label {
  display: block;
  font-size: 0.75rem;
  color: #6b7280;
  font-weight: 500;
  margin-bottom: 0.25rem;
}

.stat-value {
  display: block;
  font-size: 1.125rem;
  font-weight: 700;
  color: #1f2937;
}

.domain-description {
  font-size: 0.875rem;
  color: #6b7280;
  line-height: 1.5;
}

/* Remaining Controls Section */
.remaining-controls-section {
  padding: 6rem 2rem;
  max-width: 1400px;
  margin: 0 auto;
}

.controls-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
  gap: 2rem;
}

.control-card {
  background: white;
  padding: 2rem;
  border-radius: 16px;
  box-shadow: 0 4px 24px rgba(0, 0, 0, 0.06);
  border: 1px solid rgba(0, 0, 0, 0.05);
  transition: all 0.3s ease;
}

.control-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 12px 48px rgba(0, 0, 0, 0.12);
}

.control-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 1rem;
}

.control-priority {
  padding: 0.25rem 0.75rem;
  border-radius: 50px;
  font-size: 0.75rem;
  font-weight: 600;
  text-transform: uppercase;
}

.control-priority.High {
  background: rgba(239, 68, 68, 0.1);
  color: #dc2626;
}

.control-priority.Medium {
  background: rgba(245, 158, 11, 0.1);
  color: #d97706;
}

.control-domain {
  font-size: 0.875rem;
  color: #6b7280;
  font-weight: 500;
}

.control-title {
  font-size: 1.125rem;
  font-weight: 600;
  color: #1f2937;
  margin-bottom: 0.75rem;
}

.control-description {
  font-size: 0.875rem;
  color: #6b7280;
  line-height: 1.5;
  margin-bottom: 1.5rem;
}

.control-metrics {
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
  margin-bottom: 1.5rem;
}

.metric {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0.5rem 0;
  border-bottom: 1px solid #f3f4f6;
}

.metric:last-child {
  border-bottom: none;
}

.metric-label {
  font-size: 0.875rem;
  color: #6b7280;
  font-weight: 500;
}

.metric-value {
  font-size: 0.875rem;
  color: #1f2937;
  font-weight: 600;
}

.control-actions {
  display: flex;
  gap: 1rem;
}

.btn-primary {
  flex: 1;
  background: #1e40af;
  color: white;
  border: none;
  padding: 0.75rem 1rem;
  border-radius: 8px;
  font-weight: 600;
  font-size: 0.875rem;
  cursor: pointer;
  transition: all 0.3s ease;
}

.btn-primary:hover {
  background: #1d4ed8;
  transform: translateY(-1px);
}

.btn-secondary {
  flex: 1;
  background: white;
  color: #1e40af;
  border: 1px solid #1e40af;
  padding: 0.75rem 1rem;
  border-radius: 8px;
  font-weight: 600;
  font-size: 0.875rem;
  cursor: pointer;
  transition: all 0.3s ease;
}

.btn-secondary:hover {
  background: #1e40af;
  color: white;
}

/* Benefits Section */
.benefits-section {
  padding: 6rem 2rem;
  max-width: 1400px;
  margin: 0 auto;
}

.benefits-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 2rem;
}

.benefit-card {
  background: white;
  padding: 2rem;
  border-radius: 16px;
  box-shadow: 0 4px 24px rgba(0, 0, 0, 0.06);
  border: 1px solid rgba(0, 0, 0, 0.05);
  transition: all 0.3s ease;
  text-align: center;
}

.benefit-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 12px 48px rgba(0, 0, 0, 0.12);
}

.benefit-icon {
  width: 60px;
  height: 60px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
  margin: 0 auto 1.5rem;
}

.benefit-icon.blue { background: #1e40af; }
.benefit-icon.green { background: #10b981; }
.benefit-icon.purple { background: #7c3aed; }
.benefit-icon.orange { background: #f59e0b; }

.benefit-title {
  font-size: 1.125rem;
  font-weight: 600;
  color: #1f2937;
  margin-bottom: 0.75rem;
}

.benefit-description {
  font-size: 0.875rem;
  color: #6b7280;
  line-height: 1.5;
}

/* CTA Section */
.cta-section {
  position: relative;
  padding: 6rem 2rem;
  overflow: hidden;
}

.cta-background {
  position: absolute;
  inset: 0;
  background: #1f2937;
}

.cta-gradient {
  position: absolute;
  inset: 0;
  background: linear-gradient(135deg, 
    rgba(30, 64, 175, 0.9) 0%, 
    rgba(59, 130, 246, 0.8) 100%);
}

.cta-content {
  position: relative;
  z-index: 10;
  text-align: center;
  max-width: 800px;
  margin: 0 auto;
}

.cta-title {
  font-size: 3rem;
  font-weight: 700;
  color: white;
  margin-bottom: 1rem;
  line-height: 1.2;
}

.cta-description {
  font-size: 1.25rem;
  color: rgba(255, 255, 255, 0.9);
  line-height: 1.6;
  margin-bottom: 2.5rem;
}

.cta-actions {
  display: flex;
  justify-content: center;
  gap: 1rem;
}

.cta-primary {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  background: white;
  color: #1e40af;
  border: none;
  padding: 1rem 2rem;
  border-radius: 12px;
  font-weight: 600;
  font-size: 1rem;
  cursor: pointer;
  transition: all 0.3s ease;
}

.cta-primary:hover {
  background: #f8fafc;
  transform: translateY(-2px);
  box-shadow: 0 10px 40px rgba(255, 255, 255, 0.3);
}

.cta-secondary {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  background: transparent;
  color: white;
  border: 2px solid white;
  padding: 1rem 2rem;
  border-radius: 12px;
  font-weight: 600;
  font-size: 1rem;
  cursor: pointer;
  transition: all 0.3s ease;
}

.cta-secondary:hover {
  background: white;
  color: #1e40af;
  transform: translateY(-2px);
}

/* Footer Section */
.footer-section {
  position: relative;
  padding: 6rem 2rem;
  overflow: hidden;
}

.footer-background {
  position: absolute;
  inset: 0;
  background: #1f2937;
}

.footer-gradient {
  position: absolute;
  inset: 0;
  background: linear-gradient(135deg, 
    rgba(30, 64, 175, 0.9) 0%, 
    rgba(59, 130, 246, 0.8) 100%);
}

.footer-content {
  position: relative;
  z-index: 10;
  max-width: 1400px;
  margin: 0 auto;
}

.footer-main {
  display: grid;
  grid-template-columns: 1fr 2fr;
  gap: 4rem;
  margin-bottom: 4rem;
  align-items: flex-start;
}

.footer-brand {
  display: flex;
  flex-direction: column;
  gap: 0;
  margin: 0;
  padding: 0;
  align-items: flex-start;
}

.footer-logo {
  display: flex;
  align-items: center;
  gap: 0;
  margin: 0;
  padding: 0;
}

.logo-circle {
  width: 200px;
  height: 80px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  background: transparent;
  border: none;
  border-radius: 0;
  box-shadow: none;
  overflow: visible;
  padding: 0;
  margin: 0 0 20px 0;
}

.logo-image {
  width: 100%;
  height: 100%;
  object-fit: contain;
  background: transparent;
  border: none;
  box-shadow: none;
  border-radius: 0;
  display: block;
  margin: 0;
  padding: 0;
  line-height: 0;
}

.logo-text h3 {
  font-size: 1.875rem;
  font-weight: 800;
  color: white;
  line-height: 1;
}

.logo-text span {
  font-size: 0.875rem;
  color: rgba(255, 255, 255, 0.8);
}

.footer-description {
  font-size: 1.125rem;
  color: rgba(255, 255, 255, 0.8);
  line-height: 1.6;
  margin-bottom: 2rem;
}

.footer-social {
  display: flex;
  gap: 1rem;
}

.social-link {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 40px;
  height: 40px;
  border-radius: 8px;
  background: rgba(255, 255, 255, 0.1);
  color: white;
  transition: all 0.3s ease;
}

.social-link:hover {
  background: rgba(255, 255, 255, 0.2);
  transform: translateY(-2px);
}

.footer-links {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 2rem;
  margin-bottom: 4rem;
}

.footer-column h4 {
  font-size: 1.125rem;
  font-weight: 600;
  color: white;
  margin-bottom: 1.5rem;
}

.footer-column ul {
  list-style: none;
}

.footer-column li {
  margin-bottom: 0.75rem;
}

.footer-column a {
  color: rgba(255, 255, 255, 0.7);
  text-decoration: none;
  font-size: 0.9375rem;
  transition: color 0.3s ease;
}

.footer-column a:hover {
  color: white;
}

.footer-bottom {
  border-top: 1px solid rgba(255, 255, 255, 0.1);
  padding-top: 2rem;
  text-align: center;
}

.footer-bottom-content {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.footer-copyright {
  font-size: 0.875rem;
  color: rgba(255, 255, 255, 0.7);
}

.footer-certifications {
  display: flex;
  justify-content: center;
  gap: 1rem;
  flex-wrap: wrap;
}

.certification-badge {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  background: rgba(255, 255, 255, 0.1);
  color: white;
  padding: 0.5rem 1rem;
  border-radius: 50px;
  font-size: 0.75rem;
  font-weight: 500;
}

.certification-badge svg {
  width: 16px;
  height: 16px;
  color: #3b82f6;
}

/* Contact Section */
.contact-section {
  margin-top: 2.5rem;
  padding-top: 1.5rem;
  border-top: 1px solid rgba(255, 255, 255, 0.1);
  text-align: right;
  margin-left: auto;
  margin-right: 0;
  width: fit-content;
}

.contact-header h4 {
  font-size: 1rem;
  font-weight: 700;
  color: white;
  margin-bottom: 1rem;
  letter-spacing: 0.05em;
}

.contact-info {
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
  align-items: flex-end;
}

.contact-item {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  padding: 0.5rem 0;
  transition: all 0.3s ease;
  cursor: pointer;
}

.contact-item:hover {
  transform: translateX(5px);
}

.contact-item svg {
  color: rgba(255, 255, 255, 0.8);
  flex-shrink: 0;
}

.contact-link {
  color: rgba(255, 255, 255, 0.8);
  text-decoration: none;
  font-size: 0.875rem;
  font-weight: 500;
  transition: color 0.3s ease;
}

.contact-link:hover {
  color: white;
  text-decoration: underline;
}

/* Module Dashboards Section */
.module-dashboards-section {
  padding: 6rem 2rem;
  max-width: 1400px;
  margin: 0 auto;
}

.dashboard-cards-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
  gap: 2rem;
}

.dashboard-card {
  background: white;
  border-radius: 16px;
  overflow: hidden;
  box-shadow: 0 4px 24px rgba(0, 0, 0, 0.06);
  border: 1px solid rgba(0, 0, 0, 0.05);
  display: flex;
  flex-direction: column;
  height: 100%;
  transition: all 0.3s ease;
  position: relative;
  z-index: 2;
}

.dashboard-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 12px 48px rgba(0, 0, 0, 0.12);
}

.dashboard-card-header {
  display: flex;
  align-items: center;
  gap: 1rem;
  padding: 1.5rem;
  background: #f8fafc;
  border-bottom: 1px solid rgba(0, 0, 0, 0.1);
}

.dashboard-icon {
  width: 48px;
  height: 48px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
  flex-shrink: 0;
}

.dashboard-icon.policy { background: #1e40af; }
.dashboard-icon.compliance { background: #f59e0b; }
.dashboard-icon.risk { background: #10b981; }
.dashboard-icon.incident { background: #ef4444; }
.dashboard-icon.auditor { background: #7c3aed; }

.dashboard-info {
  flex: 1;
}

.dashboard-title {
  font-size: 1.125rem;
  font-weight: 600;
  color: #1f2937;
  margin-bottom: 0.5rem;
}

.dashboard-status {
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.status-indicator {
  width: 10px;
  height: 10px;
  border-radius: 50%;
}

.status-indicator.active {
  background: #10b981;
}

.dashboard-metrics {
  padding: 1.5rem;
  flex: 1;
}

.metric-row {
  display: flex;
  justify-content: space-between;
  margin-bottom: 1rem;
}

.metric-row:last-child {
  margin-bottom: 0;
}

.metric-item {
  display: flex;
  flex-direction: column;
  align-items: flex-end;
  gap: 0.25rem;
}

.metric-label {
  font-size: 0.75rem;
  color: #6b7280;
  font-weight: 500;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

.metric-value {
  font-size: 1.25rem;
  font-weight: 700;
  color: #1f2937;
}

.dashboard-actions {
  padding: 1.5rem;
  border-top: 1px solid rgba(0, 0, 0, 0.05);
  background: #f8fafc;
}

.dashboard-actions .btn-primary {
  width: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
  background: #1e40af;
  color: white;
  border: none;
  padding: 0.875rem 1.5rem;
  border-radius: 8px;
  font-weight: 600;
  font-size: 0.875rem;
  cursor: pointer;
  transition: all 0.3s ease;
}

.dashboard-actions .btn-primary:hover {
  background: #1d4ed8;
  transform: translateY(-1px);
  box-shadow: 0 4px 12px rgba(30, 64, 175, 0.3);
}

/* Responsive Design */
@media (max-width: 1024px) {
  .home-container {
    margin-left: 0;
  }
  
  .hero-content {
    grid-template-columns: 1fr;
    text-align: center;
  }
  
  .compliance-overview-grid {
    grid-template-columns: 1fr;
    gap: 2rem;
  }
  
  .hero-title {
    font-size: 2.5rem;
  }
  
  .hero-stats {
    grid-template-columns: repeat(2, 1fr);
  }
  
  .chart-legend {
    flex-direction: column;
    gap: 0.75rem;
  }
  
  .legend-item {
    padding: 0.2rem 0.4rem;
    font-size: 0.75rem;
  }
  
  .footer-main {
    grid-template-columns: 1fr 2fr;
    gap: 3rem;
  }
  
  .footer-links {
    grid-template-columns: repeat(4, 1fr);
    gap: 2rem;
  }
}

@media (max-width: 768px) {
  .hero-title {
    font-size: 2rem;
  }
  
  .hero-stats {
    grid-template-columns: repeat(2, 1fr);
    gap: 1rem;
  }
  
  .cta-actions {
    flex-direction: column;
    align-items: center;
  }
  
  .section-title {
    font-size: 2rem;
  }
  
  .cta-title {
    font-size: 2rem;
  }
  
  .footer-main {
    grid-template-columns: 1fr 1fr;
    gap: 3rem;
  }
  
  .footer-links {
    grid-template-columns: repeat(2, 1fr);
    gap: 2rem;
  }
  
  .footer-bottom-content {
    flex-direction: column;
    gap: 1.5rem;
  }
  
  .domains-grid {
    grid-template-columns: 1fr;
  }
  
  .controls-grid {
    grid-template-columns: 1fr;
  }
  
    .dashboard-cards-grid {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 480px) {
  .hero-content,
  .iso-compliance-section,
  .control-domains-section,
  .remaining-controls-section,
  .benefits-section,
  .cta-section,
  .footer-section,
  .module-dashboards-section {
    padding-left: 1rem;
    padding-right: 1rem;
  }
  
  .hero-title {
    font-size: 1.75rem;
  }
  
  .preview-metrics-grid {
    grid-template-columns: 1fr;
  }
  
  .compliance-details-grid {
    grid-template-columns: 1fr;
  }
  
  .domain-card,
  .control-card,
  .benefit-card,
  .dashboard-card {
    padding: 1.5rem;
  }
  
  .footer-main {
    grid-template-columns: 1fr;
    gap: 2rem;
  }
  
  .footer-links {
    grid-template-columns: repeat(2, 1fr);
    gap: 1.5rem;
  }
  
  .footer-certifications {
    flex-direction: column;
    align-items: center;
  }
  
  .footer-bottom-content {
    flex-direction: column;
    gap: 1.5rem;
  }
}

/* Policy Popup Styles */
.popup-backdrop {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(255, 255, 255, 0.9);
  z-index: 9999 !important;
  display: flex;
  align-items: center;
  justify-content: center;
  backdrop-filter: blur(2px);
}

.policy-popup {
  position: relative !important;
  z-index: 10000 !important;
  background: white;
  border-radius: 12px;
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.15);
  border: 1px solid #e5e7eb;
  min-width: 700px;
  max-width: 900px;
  max-height: 600px;
  overflow: hidden;
  animation: popupSlideIn 0.3s ease-out;
  margin: auto;
}

@keyframes popupSlideIn {
  from {
    opacity: 0;
    transform: scale(0.9) translateY(-20px);
  }
  to {
    opacity: 1;
    transform: scale(1) translateY(0);
  }
}

.popup-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 1.5rem 2rem;
  background: #f8fafc;
  border-bottom: 1px solid #e5e7eb;
  color: #1f2937;
}

.popup-header h4 {
  margin: 0;
  font-size: 1.25rem;
  font-weight: 600;
  color: #1f2937;
}

.popup-close {
  background: #e5e7eb;
  border: none;
  color: #6b7280;
  cursor: pointer;
  padding: 0.5rem;
  border-radius: 6px;
  transition: all 0.2s ease;
  display: flex;
  align-items: center;
  justify-content: center;
}

.popup-close:hover {
  background: #d1d5db;
  color: #374151;
}

.popup-content {
  padding: 2rem;
  max-height: 450px;
  overflow-y: auto;
  background: white;
}

.popup-content::-webkit-scrollbar {
  width: 6px;
}

.popup-content::-webkit-scrollbar-track {
  background: #f1f5f9;
  border-radius: 3px;
}

.popup-content::-webkit-scrollbar-thumb {
  background: #cbd5e1;
  border-radius: 3px;
}

.popup-content::-webkit-scrollbar-thumb:hover {
  background: #94a3b8;
}

.no-policies {
  text-align: center;
  color: #6b7280;
  padding: 3rem 2rem;
  font-size: 1.1rem;
}

.policies-list {
  display: flex;
  flex-direction: column;
  gap: 1.25rem;
}

.policy-item {
  padding: 1.5rem;
  background: white;
  border-radius: 8px;
  border: 1px solid #e5e7eb;
  transition: all 0.2s ease;
  margin-bottom: 1rem;
}

.policy-item:hover {
  background: #f9fafb;
  border-color: #d1d5db;
}



.policy-info {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.policy-name {
  margin: 0;
  font-size: 1.1rem;
  font-weight: 600;
  color: #1f2937;
  line-height: 1.3;
}

.policy-description {
  margin: 0;
  font-size: 0.9rem;
  color: #6b7280;
  line-height: 1.5;
}

.policy-meta {
  display: flex;
  flex-wrap: wrap;
  gap: 0.75rem;
  font-size: 0.875rem;
  align-items: center;
}

.policy-status {
  background: linear-gradient(135deg, #10b981, #059669);
  color: white;
  padding: 0.375rem 0.75rem;
  border-radius: 20px;
  font-weight: 600;
  font-size: 0.8rem;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  box-shadow: 0 2px 4px rgba(16, 185, 129, 0.2);
}

.policy-version {
  background: linear-gradient(135deg, #3b82f6, #1e40af);
  color: white;
  padding: 0.375rem 0.75rem;
  border-radius: 20px;
  font-weight: 600;
  font-size: 0.8rem;
  box-shadow: 0 2px 4px rgba(59, 130, 246, 0.2);
}

.policy-date {
  background: linear-gradient(135deg, #f59e0b, #d97706);
  color: white;
  padding: 0.375rem 0.75rem;
  border-radius: 20px;
  font-weight: 600;
  font-size: 0.8rem;
  box-shadow: 0 2px 4px rgba(245, 158, 11, 0.2);
}

/* Responsive popup */
@media (max-width: 768px) {
  .policy-popup {
    min-width: 320px;
    max-width: 95vw;
    max-height: 80vh;
  }
  
  .popup-header {
    padding: 1rem 1.5rem;
  }
  
  .popup-header h4 {
    font-size: 1.1rem;
  }
  
  .popup-content {
    padding: 1.5rem;
    max-height: 60vh;
  }
  
  .policy-item {
    padding: 1rem;
  }
}
</style> 