<template>
  <div class="dashboard-container">
    <div class="dashboard-header">
      <div class="dashboard-header-left">
        <button class="back-arrow-btn" @click="goBackToAuditManagement" title="Back to Audit Management">
          <i class="fas fa-arrow-left"></i>
        </button>
        <h1>Compliance Dashboard</h1>
      </div>
      <div class="header-actions">
        <button class="refresh-btn" @click="refreshData"><i class="fas fa-sync"></i></button>
        <button class="download-btn"><i class="fas fa-download"></i></button>
      </div>
    </div>

    <!-- Framework Filter -->
    <div class="framework-filter" style="margin-bottom: 40px;">
      <!-- First Row: Framework Filter -->
      <div class="filter-row" style="display: flex; align-items: flex-end; gap: 32px; margin-bottom: 32px; flex-wrap: nowrap; width: 100%;">
        <div class="filter-select" style="display: flex; flex-direction: column; gap: 12px; flex: 1; position: relative;">
          <label style="font-size: 13px; font-weight: 700; color: #475569; text-transform: uppercase; letter-spacing: 0.8px; margin-bottom: 4px;">Framework Selection:</label>
          <select v-model="selectedFramework" @change="fetchDashboardData" :disabled="loadingFrameworks || loadingDashboard" :class="{ 'filter-active': selectedFramework, 'filter-loading': loadingDashboard }" style="padding: 14px 16px; border: 2px solid #e2e8f0; border-radius: 8px; background: #ffffff; color: #374151; font-size: 15px; font-weight: 500; outline: none; transition: all 0.2s ease; box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1); width: 100%;">
            <option value="">All Frameworks</option>
            <option v-if="loadingFrameworks" value="" disabled>Loading frameworks...</option>
            <option v-else v-for="framework in frameworks" :key="framework.id" :value="framework.id">
              {{ framework.name }}
            </option>
          </select>
          <span v-if="selectedFramework" class="filter-indicator">
            <i class="fas fa-check-circle"></i>
          </span>
          <div v-if="loadingDashboard" class="filter-loading-indicator" style="position: absolute; right: 16px; top: 50%; transform: translateY(-50%); color: #4CAF50; font-size: 14px;">
            <i class="fas fa-spinner fa-spin"></i>
          </div>
        </div>
      </div>
      
      <!-- Second Row: Time Range, Category, Priority, Clear Button -->
      <div class="filter-row" style="display: flex; align-items: flex-end; gap: 32px; flex-wrap: nowrap; justify-content: flex-start; width: 100%;">
        <div class="filter-select" style="display: flex; flex-direction: column; gap: 12px; flex: 1;">
          <label style="font-size: 13px; font-weight: 700; color: #475569; text-transform: uppercase; letter-spacing: 0.8px; margin-bottom: 4px;">Time Range:</label>
          <select v-model="selectedTimeRange" @change="fetchDashboardData" style="padding: 12px 14px; border: 2px solid #e2e8f0; border-radius: 8px; background: #ffffff; color: #374151; font-size: 14px; font-weight: 500; outline: none; width: 100%; transition: all 0.2s ease; box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);">
            <option value="Last 6 Months">Last 6 Months</option>
            <option value="Last 3 Months">Last 3 Months</option>
            <option value="Last Month">Last Month</option>
            <option value="Last Week">Last Week</option>
          </select>
        </div>
        <div class="filter-select" style="display: flex; flex-direction: column; gap: 12px; flex: 1;">
          <label style="font-size: 13px; font-weight: 700; color: #475569; text-transform: uppercase; letter-spacing: 0.8px; margin-bottom: 4px;">Category:</label>
          <select v-model="selectedCategory" @change="fetchDashboardData" style="padding: 12px 14px; border: 2px solid #e2e8f0; border-radius: 8px; background: #ffffff; color: #374151; font-size: 14px; font-weight: 500; outline: none; width: 100%; transition: all 0.2s ease; box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);">
            <option value="All Categories">All Categories</option>
            <option value="Security">Security</option>
            <option value="Compliance">Compliance</option>
            <option value="Operational">Operational</option>
          </select>
        </div>
        <div class="filter-select" style="display: flex; flex-direction: column; gap: 12px; flex: 1;">
          <label style="font-size: 13px; font-weight: 700; color: #475569; text-transform: uppercase; letter-spacing: 0.8px; margin-bottom: 4px;">Priority:</label>
          <select v-model="selectedPriority" @change="fetchDashboardData" style="padding: 12px 14px; border: 2px solid #e2e8f0; border-radius: 8px; background: #ffffff; color: #374151; font-size: 14px; font-weight: 500; outline: none; width: 100%; transition: all 0.2s ease; box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);">
            <option value="All Priorities">All Priorities</option>
            <option value="High">High</option>
            <option value="Medium">Medium</option>
            <option value="Low">Low</option>
          </select>
        </div>
        <div class="filter-select" style="display: flex; flex-direction: column; gap: 12px; min-width: 120px; flex: 0 0 120px;">
          <label style="visibility: hidden; height: 24px; font-size: 13px; margin-bottom: 4px;">.</label>
          <button class="clear-filters-btn" @click="clearFilters" title="Clear All Filters" style="background: linear-gradient(135deg, #ef4444, #dc2626); color: white; border: none; font-weight: 600; text-transform: uppercase; letter-spacing: 0.5px; font-size: 12px; padding: 12px 16px; border-radius: 8px; display: inline-flex; align-items: center; justify-content: center; gap: 8px; cursor: pointer; white-space: nowrap; width: 100%; transition: all 0.2s ease; box-shadow: 0 2px 4px rgba(239, 68, 68, 0.2);">
            <i class="fas fa-times-circle"></i>
            Clear
          </button>
        </div>
      </div>
    </div>

    <!-- Filter Summary -->
    <div v-if="hasActiveFilters" class="filter-summary" style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 16px 20px; border-radius: 12px; margin-bottom: 24px; box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);">
      <div style="display: flex; align-items: center; gap: 12px;">
        <i class="fas fa-filter" style="font-size: 16px;"></i>
        <span style="font-weight: 600; font-size: 14px;">Active Filters:</span>
        <div style="display: flex; gap: 8px; flex-wrap: wrap;">
          <span v-if="selectedFramework" class="filter-tag" style="background: rgba(255, 255, 255, 0.2); padding: 4px 8px; border-radius: 6px; font-size: 12px; font-weight: 500;">
            Framework: {{ getFrameworkName(selectedFramework) }}
          </span>
          <span v-if="selectedTimeRange !== 'Last 6 Months'" class="filter-tag" style="background: rgba(255, 255, 255, 0.2); padding: 4px 8px; border-radius: 6px; font-size: 12px; font-weight: 500;">
            Time: {{ selectedTimeRange }}
          </span>
          <span v-if="selectedCategory !== 'All Categories'" class="filter-tag" style="background: rgba(255, 255, 255, 0.2); padding: 4px 8px; border-radius: 6px; font-size: 12px; font-weight: 500;">
            Category: {{ selectedCategory }}
          </span>
          <span v-if="selectedPriority !== 'All Priorities'" class="filter-tag" style="background: rgba(255, 255, 255, 0.2); padding: 4px 8px; border-radius: 6px; font-size: 12px; font-weight: 500;">
            Priority: {{ selectedPriority }}
          </span>
        </div>
      </div>
    </div>

    <div class="metrics-grid">
      <!-- Approval Rate Card -->
      <div class="metric-card">
        <div class="metric-icon compliance-icon">
          <i class="fas fa-check-circle"></i>
        </div>
        <div class="metric-content">
          <h3>Approval Rate</h3>
          <div class="metric-value">
            <span class="percentage">{{ dashboardData.approval_rate }}%</span>
          </div>
          <div class="metric-change">
            Based on {{ dashboardData.total_count }} compliances
          </div>
        </div>
      </div>

      <!-- Active Compliances Card -->
      <div class="metric-card">
        <div class="metric-icon policies-icon">
          <i class="fas fa-file-alt"></i>
        </div>
        <div class="metric-content">
          <h3>Active Compliances</h3>
          <div class="metric-value">
            <span class="number">{{ dashboardData.status_counts.active_compliance || 0 }}</span>
          </div>
          <div class="metric-change">
            Active and Approved
          </div>
        </div>
      </div>

      <!-- Total Findings Card -->
      <div class="metric-card">
        <div class="metric-icon risk-icon">
          <i class="fas fa-list"></i>
        </div>
        <div class="metric-content">
          <h3>Total Findings</h3>
          <div class="metric-value">
            <span class="number">{{ dashboardData.total_findings }}</span>
          </div>
          <div class="metric-change">
            Across all compliances
          </div>
        </div>
      </div>

      <!-- Under Review Card -->
      <div class="metric-card">
        <div class="metric-icon review-icon">
          <i class="fas fa-clock"></i>
        </div>
        <div class="metric-content">
          <h3>Under Review</h3>
          <div class="metric-value">
            <span class="number">{{ dashboardData.status_counts.under_review }}</span>
          </div>
          <div class="metric-change">
            Pending review
          </div>
        </div>
      </div>
    </div>

    <!-- Charts Grid - 2x2 Layout with 5th chart in new row -->
    <div class="charts-grid">
      <!-- Chart 1: Compliance vs Criticality (Bar Chart) -->
      <div class="chart-card">
        <div class="chart-header">
          <h2>Compliance vs Criticality</h2>
          <div class="chart-icon">
            <i class="fas fa-chart-bar"></i>
          </div>
        </div>
        <div class="chart-container">
          <canvas id="criticalityChart"></canvas>
        </div>
      </div>
      
      <!-- Chart 2: Compliance vs Status (Donut Chart) -->
      <div class="chart-card">
        <div class="chart-header">
          <h2>Compliance vs Status</h2>
          <div class="chart-icon">
            <i class="fas fa-chart-pie"></i>
          </div>
        </div>
        <div class="chart-container">
          <canvas id="statusChart"></canvas>
        </div>
      </div>
      
      <!-- Chart 3: Compliance vs Active/Inactive (Bar Chart) -->
      <div class="chart-card">
        <div class="chart-header">
          <h2>Compliance vs Active/Inactive</h2>
          <div class="chart-icon">
            <i class="fas fa-chart-bar"></i>
          </div>
        </div>
        <div class="chart-container">
          <canvas id="activeInactiveChart"></canvas>
        </div>
      </div>
      
      <!-- Chart 4: Compliance vs Manual/Automatic (Donut Chart) -->
      <div class="chart-card">
        <div class="chart-header">
          <h2>Compliance vs Manual/Automatic</h2>
          <div class="chart-icon">
            <i class="fas fa-chart-pie"></i>
          </div>
        </div>
        <div class="chart-container">
          <canvas id="manualAutomaticChart"></canvas>
        </div>
      </div>
    </div>

    <!-- Chart 5: Compliance vs Maturity Level (Bar Chart) - Full Width -->
    <div class="chart-row-single">
      <div class="chart-card">
        <div class="chart-header">
          <h2>Compliance vs Maturity Level</h2>
          <div class="chart-icon">
            <i class="fas fa-chart-bar"></i>
          </div>
        </div>
        <div class="chart-container">
          <canvas id="maturityLevelChart"></canvas>
        </div>
      </div>
    </div>

    <!-- Recent Activity Section -->
    <div class="recent-section">
      <div class="recent-activity">
        <div class="activity-header">
          <h2>Recent Activity</h2>
          <button class="more-options" @click="refreshRecentActivities">
            <i class="fas fa-sync" :class="{ 'fa-spin': loadingActivities }"></i>
          </button>
        </div>
        <div class="activity-list">
          <div v-if="loadingActivities" class="activity-loading">
            <i class="fas fa-spinner fa-spin"></i>
            <span>Loading recent activities...</span>
          </div>
          <div v-else-if="recentActivities.length === 0" class="activity-empty">
            <i class="fas fa-inbox"></i>
            <span>No recent activities found</span>
          </div>
          <div v-else v-for="(activity, index) in recentActivities" :key="index" class="activity-item">
            <div class="activity-icon" :class="activity.type">
              <i :class="activity.icon"></i>
            </div>
            <div class="activity-details">
              <h4>{{ activity.title }}</h4>
              <p>{{ activity.description }}</p>
              <span class="activity-time">{{ activity.time }}</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  PointElement,
  LineElement,
  ArcElement,
  RadialLinearScale,
  Title,
  Tooltip,
  Legend
} from 'chart.js'
import '@fortawesome/fontawesome-free/css/all.min.css'
import { complianceService } from '@/services/api'

ChartJS.register(
  CategoryScale,
  LinearScale,
  BarElement,
  PointElement,
  LineElement,
  ArcElement,
  RadialLinearScale,
  Title,
  Tooltip,
  Legend
)

export default {
  name: 'ComplianceDashboard',
  data() {
    return {
      selectedFramework: '',
      selectedTimeRange: 'Last 6 Months',
      selectedCategory: 'All Categories',
      selectedPriority: 'All Priorities',
      frameworks: [],
      loadingFrameworks: false,
      api: {
        complianceService
      },
      dashboardData: {
        status_counts: {
          approved: 0,
          active: 0,
          under_review: 0
        },
        total_count: 0,
        total_findings: 0,
        approval_rate: 0
      },
      charts: {
        criticalityChart: null,
        statusChart: null,
        activeInactiveChart: null,
        manualAutomaticChart: null,
        maturityLevelChart: null
      },
      chartData: {
        criticality: null,
        status: null,
        activeInactive: null,
        manualAutomatic: null,
        maturityLevel: null
      },
      recentActivities: [],
      loadingActivities: false,
      activityRefreshInterval: null,
      loadingDashboard: false
    }
  },
  computed: {
    hasActiveFilters() {
      return this.selectedFramework || 
             this.selectedTimeRange !== 'Last 6 Months' || 
             this.selectedCategory !== 'All Categories' || 
             this.selectedPriority !== 'All Priorities'
    }
  },
  mounted() {
    this.fetchFrameworks()
    this.fetchDashboardData()
    this.fetchRecentActivities()
    
    // Auto-refresh activities every 5 minutes
    this.activityRefreshInterval = setInterval(() => {
      this.fetchRecentActivities()
    }, 300000) // 5 minutes
  },
  beforeUnmount() {
    this.destroyAllCharts()
    if (this.activityRefreshInterval) {
      clearInterval(this.activityRefreshInterval)
    }
  },
  beforeRouteLeave(to, from, next) {
    this.destroyAllCharts()
    if (this.activityRefreshInterval) {
      clearInterval(this.activityRefreshInterval)
    }
    next()
  },
  methods: {
    destroyAllCharts() {
      Object.values(this.charts).forEach(chart => {
        if (chart) {
          chart.destroy()
        }
      })
      this.charts = {
        criticalityChart: null,
        statusChart: null,
        activeInactiveChart: null,
        manualAutomaticChart: null,
        maturityLevelChart: null
      }
    },
    
    async fetchFrameworks() {
      try {
        this.loadingFrameworks = true
        const response = await this.api.complianceService.getComplianceFrameworks()
        console.log('Frameworks API response:', response.data)
        
        // Handle the API response format
        let frameworksData = []
        if (response.data.success && response.data.frameworks) {
          frameworksData = response.data.frameworks
        } else if (response.data.success && Array.isArray(response.data.data)) {
          frameworksData = response.data.data
        } else if (Array.isArray(response.data)) {
          frameworksData = response.data
        } else {
          console.error('Unexpected frameworks response format:', response.data)
          this.frameworks = []
          return
        }
        
        this.frameworks = frameworksData.map(framework => ({
          id: framework.id || framework.FrameworkId,
          name: framework.name || framework.FrameworkName || 'Unknown Framework'
        }))
        
        console.log('Processed frameworks:', this.frameworks)
      } catch (error) {
        console.error('Error fetching frameworks:', error)
        this.frameworks = []
      } finally {
        this.loadingFrameworks = false
      }
    },
    
    async fetchRecentActivities() {
      try {
        this.loadingActivities = true
        console.log('Fetching recent activities...')
        
        // Fetch different types of activities in parallel
        const [approvalsResponse, frameworksResponse] = await Promise.all([
          this.api.complianceService.getCompliancePolicyApprovals({ reviewer_id: 2 }), // Default reviewer
          this.api.complianceService.getComplianceFrameworks()
        ])
        
        let activities = []
        
        // Process policy approvals for recent activities
        if (approvalsResponse.data.success && approvalsResponse.data.data) {
          const approvals = approvalsResponse.data.data
          
          // Sort approvals by most recent first
          const sortedApprovals = approvals.sort((a, b) => {
            const dateA = new Date(a.ApprovedDate || a.ExtractedData?.CreatedByDate || '1970-01-01')
            const dateB = new Date(b.ApprovedDate || b.ExtractedData?.CreatedByDate || '1970-01-01')
            return dateB - dateA
          })
          
          // Process different types of activities
          sortedApprovals.slice(0, 10).forEach(approval => {
            const extractedData = approval.ExtractedData || {}
            const complianceTitle = extractedData.ComplianceTitle || extractedData.ComplianceItemDescription || 'Unknown Compliance'
            const createdBy = extractedData.CreatedByName || 'Unknown User'
            const version = extractedData.ComplianceVersion || '1.0'
            
            // Determine activity type based on approval status and data
            if (approval.ApprovedNot === true) {
              // Approved compliance
              activities.push({
                type: 'approved',
                icon: 'fas fa-check-circle',
                title: 'Compliance Approved',
                description: `"${this.truncateText(complianceTitle, 50)}" approved by reviewer`,
                time: this.formatRelativeTime(approval.ApprovedDate),
                metadata: {
                  complianceId: extractedData.compliance_id,
                  version: version,
                  approver: 'Reviewer'
                }
              })
            } else if (approval.ApprovedNot === false) {
              // Rejected compliance
              activities.push({
                type: 'rejected',
                icon: 'fas fa-times-circle',
                title: 'Compliance Rejected',
                description: `"${this.truncateText(complianceTitle, 50)}" needs revision`,
                time: this.formatRelativeTime(approval.ApprovedDate),
                metadata: {
                  complianceId: extractedData.compliance_id,
                  version: version,
                  reviewer: 'Reviewer'
                }
              })
            } else if (approval.ApprovedNot === null) {
              // Check if it's a deactivation request
              if (extractedData.type === 'compliance_deactivation' || extractedData.RequestType === 'Change Status to Inactive') {
                activities.push({
                  type: 'deactivation',
                  icon: 'fas fa-power-off',
                  title: 'Deactivation Request',
                  description: `Deactivation requested for compliance ID ${extractedData.compliance_id}`,
                  time: this.formatRelativeTime(extractedData.CreatedByDate),
                  metadata: {
                    complianceId: extractedData.compliance_id,
                    reason: extractedData.reason || 'No reason provided'
                  }
                })
              } else {
                // Check if it's a new version (higher version number)
                if (parseFloat(version) > 1.0) {
                  activities.push({
                    type: 'version',
                    icon: 'fas fa-code-branch',
                    title: 'New Version Created',
                    description: `Version ${version} of "${this.truncateText(complianceTitle, 40)}" by ${createdBy}`,
                    time: this.formatRelativeTime(extractedData.CreatedByDate),
                    metadata: {
                      complianceId: extractedData.compliance_id,
                      version: version,
                      creator: createdBy
                    }
                  })
                } else {
                  // New compliance under review
                  activities.push({
                    type: 'created',
                    icon: 'fas fa-plus-circle',
                    title: 'New Compliance Created',
                    description: `"${this.truncateText(complianceTitle, 50)}" created by ${createdBy}`,
                    time: this.formatRelativeTime(extractedData.CreatedByDate),
                    metadata: {
                      complianceId: extractedData.compliance_id,
                      version: version,
                      creator: createdBy
                    }
                  })
                }
              }
            }
          })
        }
        
        // Try to get additional recent compliance data from frameworks
        if (frameworksResponse.data && Array.isArray(frameworksResponse.data)) {
          // Get recent compliances from the first few subpolicies
          try {
            const framework = frameworksResponse.data[0]
            if (framework) {
              const policiesResponse = await this.api.complianceService.getCompliancePolicies(framework.id)
              if (policiesResponse.data && Array.isArray(policiesResponse.data)) {
                const policy = policiesResponse.data[0]
                if (policy) {
                  const subpoliciesResponse = await this.api.complianceService.getComplianceSubPolicies(policy.id)
                  if (subpoliciesResponse.data && Array.isArray(subpoliciesResponse.data)) {
                    const subpolicy = subpoliciesResponse.data[0]
                    if (subpolicy) {
                      const compliancesResponse = await this.api.complianceService.getCompliancesBySubPolicy(subpolicy.id)
                      if (compliancesResponse.data.success && compliancesResponse.data.data) {
                        // Process recent compliances
                        const complianceGroups = compliancesResponse.data.data
                        complianceGroups.slice(0, 3).forEach((group) => {
                          if (group && group.length > 0) {
                            const latestCompliance = group[0] // Latest version in the group
                            
                            // Avoid duplicates by checking if we already have this compliance
                            const existingActivity = activities.find(a => 
                              a.metadata?.complianceId === latestCompliance.ComplianceId
                            )
                            
                            if (!existingActivity && latestCompliance.CreatedByDate) {
                              const activityDate = new Date(latestCompliance.CreatedByDate)
                              const now = new Date()
                              const daysDiff = (now - activityDate) / (1000 * 60 * 60 * 24)
                              
                              // Only show activities from the last 30 days
                              if (daysDiff <= 30) {
                                activities.push({
                                  type: 'updated',
                                  icon: 'fas fa-edit',
                                  title: 'Compliance Updated',
                                  description: `"${this.truncateText(latestCompliance.ComplianceItemDescription || 'Compliance item', 50)}" modified`,
                                  time: this.formatRelativeTime(latestCompliance.CreatedByDate),
                                  metadata: {
                                    complianceId: latestCompliance.ComplianceId,
                                    version: latestCompliance.ComplianceVersion,
                                    creator: latestCompliance.CreatedByName
                                  }
                                })
                              }
                            }
                          }
                        })
                      }
                    }
                  }
                }
              }
            }
          } catch (error) {
            console.log('Could not fetch additional compliance data:', error.message)
            // Continue without additional data
          }
        }
        
        // Sort all activities by time (most recent first) and limit to top 10
        activities.sort((a, b) => {
          const timeA = this.parseRelativeTime(a.time)
          const timeB = this.parseRelativeTime(b.time)
          return timeA - timeB // Sort by actual time difference (smaller = more recent)
        })
        
        // Remove duplicates based on description and limit to 8 items
        const uniqueActivities = activities.filter((activity, index, self) => 
          index === self.findIndex(a => a.description === activity.description)
        ).slice(0, 8)
        
        this.recentActivities = uniqueActivities
        console.log(`Loaded ${this.recentActivities.length} recent activities`)
        
      } catch (error) {
        console.error('Error fetching recent activities:', error)
        // Set fallback activities on error
        this.recentActivities = [{
          type: 'error',
          icon: 'fas fa-exclamation-triangle',
          title: 'Unable to Load Activities',
          description: 'Please check your connection and try again',
          time: 'now'
        }]
      } finally {
        this.loadingActivities = false
      }
    },
    
    truncateText(text, maxLength) {
      if (!text) return 'Unknown'
      return text.length > maxLength ? text.substring(0, maxLength) + '...' : text
    },
    
    formatRelativeTime(dateString) {
      if (!dateString) return 'Unknown time'
      
      try {
        const date = new Date(dateString)
        const now = new Date()
        const diffInSeconds = Math.floor((now - date) / 1000)
        
        if (diffInSeconds < 60) {
          return 'Just now'
        } else if (diffInSeconds < 3600) {
          const minutes = Math.floor(diffInSeconds / 60)
          return `${minutes} minute${minutes === 1 ? '' : 's'} ago`
        } else if (diffInSeconds < 86400) {
          const hours = Math.floor(diffInSeconds / 3600)
          return `${hours} hour${hours === 1 ? '' : 's'} ago`
        } else if (diffInSeconds < 604800) {
          const days = Math.floor(diffInSeconds / 86400)
          return `${days} day${days === 1 ? '' : 's'} ago`
        } else {
          const weeks = Math.floor(diffInSeconds / 604800)
          return `${weeks} week${weeks === 1 ? '' : 's'} ago`
        }
      } catch (error) {
        console.error('Error formatting date:', error)
        return 'Unknown time'
      }
    },
    
    parseRelativeTime(timeString) {
      // Convert relative time back to seconds for sorting
      if (timeString === 'Just now') return 0
      
      const match = timeString.match(/(\d+)\s+(minute|hour|day|week)s?\s+ago/)
      if (match) {
        const value = parseInt(match[1])
        const unit = match[2]
        
        switch (unit) {
          case 'minute': return value * 60
          case 'hour': return value * 3600
          case 'day': return value * 86400
          case 'week': return value * 604800
          default: return 999999
        }
      }
      
      return 999999 // Unknown time goes to end
    },
    
    refreshRecentActivities() {
      this.fetchRecentActivities()
    },

    async fetchDashboardData() {
      try {
        this.loadingDashboard = true
        console.log('Starting fetchDashboardData for compliance...')
        console.log('Current filters - Framework:', this.selectedFramework, 'Time:', this.selectedTimeRange, 'Category:', this.selectedCategory, 'Priority:', this.selectedPriority)

        // Fetch dashboard summary data
        let dashboardResponse
        try {
          const dashboardRequest = {}
          
          // Add framework filter if selected
          if (this.selectedFramework && this.selectedFramework !== '') {
            dashboardRequest.framework_id = this.selectedFramework
            console.log('Applying framework filter to dashboard:', this.selectedFramework)
          } else {
            console.log('No framework filter applied')
          }
          
          // Add other filters
          if (this.selectedTimeRange && this.selectedTimeRange !== 'Last 6 Months') {
            dashboardRequest.timeRange = this.selectedTimeRange
          }
          
          if (this.selectedCategory && this.selectedCategory !== 'All Categories') {
            dashboardRequest.category = this.selectedCategory
          }
          
          if (this.selectedPriority && this.selectedPriority !== 'All Priorities') {
            dashboardRequest.priority = this.selectedPriority
          }
          
          console.log('Dashboard request with filters:', dashboardRequest)
          console.log('Making API call to:', this.api.complianceService.getComplianceDashboard.toString())
          dashboardResponse = await this.api.complianceService.getComplianceDashboard(dashboardRequest)
          console.log('Compliance Dashboard API Response:', dashboardResponse.data)
        } catch (err) {
          console.error('Error fetching dashboard data:', err)
          console.error('Error details:', err.response?.data || err.message)
          throw new Error(`Dashboard fetch failed: ${err.message}`)
        }

        // Fetch data for each chart
        const chartPromises = [
          this.fetchChartData('Criticality', 'bar'),
          this.fetchChartData('Status', 'doughnut'),
          this.fetchChartData('ActiveInactive', 'bar'),
          this.fetchChartData('ManualAutomatic', 'doughnut'),
          this.fetchChartData('MaturityLevel', 'bar')
        ]

        const [criticalityData, statusData, activeInactiveData, manualAutomaticData, maturityLevelData] = await Promise.all(chartPromises)

        if (dashboardResponse.data && dashboardResponse.data.success) {
          const summary = dashboardResponse.data.data?.summary || {}
          console.log('Dashboard summary data:', summary)
          
          this.dashboardData = {
            status_counts: summary.status_counts || {},
            total_count: summary.total_count || 0,
            total_findings: summary.total_findings || 0,
            approval_rate: summary.approval_rate || 0
          }
          
          // Update chart data
          this.chartData = {
            criticality: criticalityData,
            status: statusData,
            activeInactive: activeInactiveData,
            manualAutomatic: manualAutomaticData,
            maturityLevel: maturityLevelData
          }
          
          console.log('Updated chart data:', this.chartData)
          
          // Wait for the next tick to ensure DOM is updated
          await this.$nextTick()
          this.updateAllCharts()
        } else {
          const errorMessage = dashboardResponse.data?.message || 'API request failed'
          console.error('API Error:', errorMessage)
          throw new Error(errorMessage)
        }
      } catch (error) {
        console.error('Error in fetchDashboardData:', error)
        
        // Set default values on error
        this.dashboardData = {
          status_counts: { approved: 0, active: 0, under_review: 0 },
          total_count: 0,
          total_findings: 0,
          approval_rate: 0
        }
        
        const defaultChartData = {
          labels: ['No Data'],
          datasets: [{
            label: 'Error Loading Data',
            data: [0],
            backgroundColor: 'rgba(244, 67, 54, 0.6)',
            borderColor: '#F44336',
            borderWidth: 1
          }]
        }
        
        this.chartData = {
          criticality: defaultChartData,
          status: defaultChartData,
          activeInactive: defaultChartData,
          manualAutomatic: defaultChartData,
          maturityLevel: defaultChartData
        }
        
        await this.$nextTick()
        this.updateAllCharts()
      } finally {
        this.loadingDashboard = false
      }
    },
    async fetchChartData(yAxis, chartType) {
      try {
        const requestData = {
          xAxis: 'Compliance',
          yAxis: yAxis
        }
        
        // Add framework filter if selected
        if (this.selectedFramework && this.selectedFramework !== '') {
          requestData.frameworkId = this.selectedFramework
          console.log(`Applying framework filter for ${yAxis} chart:`, this.selectedFramework)
        } else {
          console.log(`No framework filter applied for ${yAxis} chart`)
        }
        
        // Add other filters
        if (this.selectedTimeRange && this.selectedTimeRange !== 'Last 6 Months') {
          requestData.timeRange = this.selectedTimeRange
        }
        
        if (this.selectedCategory && this.selectedCategory !== 'All Categories') {
          requestData.category = this.selectedCategory
        }
        
        if (this.selectedPriority && this.selectedPriority !== 'All Priorities') {
          requestData.priority = this.selectedPriority
        }
        
        console.log(`Fetching ${yAxis} chart data with request:`, requestData)
        console.log('Making analytics API call to:', this.api.complianceService.getComplianceAnalytics.toString())
        const response = await this.api.complianceService.getComplianceAnalytics(requestData)
        
        console.log(`${yAxis} chart response:`, response.data)
        
        if (response.data && response.data.success && response.data.chartData) {
          return response.data.chartData
        } else {
          console.warn(`No data received for ${yAxis} chart`)
          return this.getDefaultChartData(chartType)
        }
      } catch (error) {
        console.error(`Error fetching ${yAxis} chart data:`, error)
        return this.getDefaultChartData(chartType)
      }
    },
    getDefaultChartData(chartType) {
      const defaultData = {
        labels: ['No Data Available'],
        datasets: [{
          label: 'No Data',
          data: [1],
          backgroundColor: 'rgba(158, 158, 158, 0.6)',
          borderColor: '#9E9E9E',
          borderWidth: 1
        }]
      }
      
      if (chartType === 'doughnut') {
        defaultData.datasets[0].backgroundColor = [
          'rgba(255, 99, 132, 0.8)',
          'rgba(54, 162, 235, 0.8)',
          'rgba(255, 206, 86, 0.8)'
        ]
        defaultData.datasets[0].borderColor = [
          'rgb(255, 99, 132)',
          'rgb(54, 162, 235)',
          'rgb(255, 206, 86)'
        ]
      }
      
      return defaultData
    },
    updateAllCharts() {
      this.updateChart('criticalityChart', 'bar', this.chartData.criticality)
      this.updateChart('statusChart', 'doughnut', this.chartData.status)
      this.updateChart('activeInactiveChart', 'bar', this.chartData.activeInactive)
      this.updateChart('manualAutomaticChart', 'doughnut', this.chartData.manualAutomatic)
      this.updateChart('maturityLevelChart', 'bar', this.chartData.maturityLevel)
    },
    updateChart(chartId, chartType, chartData) {
      try {
        // Destroy existing chart if it exists
        if (this.charts[chartId]) {
          this.charts[chartId].destroy()
        }

        // Get the canvas element
        const canvas = document.getElementById(chartId)
        if (!canvas) {
          console.error(`Chart canvas not found: ${chartId}`)
          return
        }

        // Create the chart configuration
        const config = this.createChartConfig(chartType, chartData)

        // Create new chart instance
        this.charts[chartId] = new ChartJS(canvas, config)
      } catch (error) {
        console.error(`Error in updateChart for ${chartId}:`, error)
        this.charts[chartId] = null
      }
    },
    createChartConfig(chartType, chartData) {
      if (!chartData) {
        return {
          type: chartType,
          data: {
            labels: ['No Data'],
            datasets: [{
              label: 'No Data',
              data: [0],
              backgroundColor: 'rgba(200, 200, 200, 0.5)',
              borderColor: '#ccc',
              borderWidth: 1
            }]
          },
          options: this.getChartOptions(chartType)
        }
      }

      // Create dataset with proper colors
      const dataset = {
        label: chartData.datasets[0]?.label || `Compliance Data`,
        data: chartData.datasets[0]?.data || [],
        backgroundColor: this.getBackgroundColors(chartType, chartData.labels),
        borderColor: this.getBorderColors(chartType, chartData.labels),
        borderWidth: 1
      }

      // Add pie/doughnut specific properties
      if (['pie', 'doughnut'].includes(chartType)) {
        dataset.backgroundColor = this.getBackgroundColors(chartType, chartData.labels).map(color => 
          color.replace('0.6', '0.8') // Make pie/doughnut colors more opaque
        )
      }

      return {
        type: chartType,
        data: {
          labels: chartData.labels,
          datasets: [dataset]
        },
        options: this.getChartOptions(chartType)
      }
    },
    getChartOptions(chartType) {
      const options = {
        responsive: true,
        maintainAspectRatio: false,
        animation: {
          duration: 800,
          easing: 'easeInOutQuad'
        },
        plugins: {
          legend: {
            display: ['pie', 'doughnut'].includes(chartType),
            position: ['pie', 'doughnut'].includes(chartType) ? 'right' : 'top',
            labels: {
              padding: 20,
              usePointStyle: true,
              font: {
                size: 12
              }
            }
          },
          tooltip: {
            enabled: true,
            backgroundColor: 'rgba(0, 0, 0, 0.8)',
            titleColor: 'white',
            bodyColor: 'white',
            borderColor: 'rgba(255, 255, 255, 0.1)',
            borderWidth: 1,
            cornerRadius: 6,
            displayColors: true,
            callbacks: {
              label: (context) => {
                if (['pie', 'doughnut'].includes(chartType)) {
                  const label = context.label || ''
                  const value = context.raw || 0
                  const total = context.chart.data.datasets[0].data.reduce((a, b) => a + b, 0)
                  const percentage = ((value / total) * 100).toFixed(1)
                  return `${label}: ${value} (${percentage}%)`
                }
                return `${context.dataset.label}: ${context.raw}`
              }
            }
          }
        },
        layout: {
          padding: {
            top: 10,
            bottom: 10,
            left: 10,
            right: 10
          }
        }
      }

      // Add scales for bar and line charts
      if (['bar', 'line'].includes(chartType)) {
        options.scales = {
          x: {
            grid: {
              display: false
            },
            ticks: {
              font: {
                size: 11
              }
            }
          },
          y: {
            beginAtZero: true,
            grid: {
              color: 'rgba(0, 0, 0, 0.1)'
            },
            ticks: {
              stepSize: 1,
              precision: 0,
              font: {
                size: 11
              }
            }
          }
        }
      }

      // Special options for doughnut charts
      if (chartType === 'doughnut') {
        options.cutout = '60%'
      }

      return options
    },

    getBackgroundColors(chartType, labels) {
      const colorMaps = {
        Criticality: {
          'High': 'rgba(244, 67, 54, 0.6)',
          'Medium': 'rgba(255, 152, 0, 0.6)',
          'Low': 'rgba(76, 175, 80, 0.6)'
        },
        Status: {
          'Approved': 'rgba(76, 175, 80, 0.6)',
          'Under Review': 'rgba(255, 152, 0, 0.6)',
          'Rejected': 'rgba(244, 67, 54, 0.6)',
          'Active': 'rgba(33, 150, 243, 0.6)'
        },
        ActiveInactive: {
          'Active': 'rgba(76, 175, 80, 0.6)',
          'Inactive': 'rgba(158, 158, 158, 0.6)'
        },
        ManualAutomatic: {
          'Manual': 'rgba(33, 150, 243, 0.6)',
          'Automatic': 'rgba(156, 39, 176, 0.6)'
        },
        MaturityLevel: {
          'Initial': 'rgba(244, 67, 54, 0.6)',
          'Developing': 'rgba(255, 152, 0, 0.6)',
          'Defined': 'rgba(255, 235, 59, 0.6)',
          'Managed': 'rgba(76, 175, 80, 0.6)',
          'Optimizing': 'rgba(33, 150, 243, 0.6)'
        }
      }

      // For doughnut charts, use a predefined color palette
      if (chartType === 'doughnut') {
        return [
          'rgba(255, 99, 132, 0.8)',
          'rgba(54, 162, 235, 0.8)',
          'rgba(255, 206, 86, 0.8)',
          'rgba(75, 192, 192, 0.8)',
          'rgba(153, 102, 255, 0.8)',
          'rgba(255, 159, 64, 0.8)'
        ]
      }

      // For bar charts, map colors based on labels
      return labels?.map(label => {
        // Try to find the category based on the chart type
        let category = 'Criticality'
        if (chartType === 'bar') {
          // This is a simplified mapping - you might need to adjust based on your data
          category = 'Criticality' // or other categories depending on the chart
        }
        
        return colorMaps[category]?.[label] || 'rgba(158, 158, 158, 0.6)'
      }) || []
    },
    getBorderColors(chartType, labels) {
      const colorMaps = {
        Criticality: {
          'High': '#F44336',
          'Medium': '#FF9800',
          'Low': '#4CAF50'
        },
        Status: {
          'Approved': '#4CAF50',
          'Under Review': '#FF9800',
          'Rejected': '#F44336',
          'Active': '#2196F3'
        },
        ActiveInactive: {
          'Active': '#4CAF50',
          'Inactive': '#9E9E9E'
        },
        ManualAutomatic: {
          'Manual': '#2196F3',
          'Automatic': '#9C27B0'
        },
        MaturityLevel: {
          'Initial': '#F44336',
          'Developing': '#FF9800',
          'Defined': '#FFEB3B',
          'Managed': '#4CAF50',
          'Optimizing': '#2196F3'
        }
      }

      // For doughnut charts, use a predefined color palette
      if (chartType === 'doughnut') {
        return [
          'rgb(255, 99, 132)',
          'rgb(54, 162, 235)',
          'rgb(255, 206, 86)',
          'rgb(75, 192, 192)',
          'rgb(153, 102, 255)',
          'rgb(255, 159, 64)'
        ]
      }

      // For bar charts, map colors based on labels
      return labels?.map(label => {
        // Try to find the category based on the chart type
        let category = 'Criticality'
        if (chartType === 'bar') {
          // This is a simplified mapping - you might need to adjust based on your data
          category = 'Criticality' // or other categories depending on the chart
        }
        
        return colorMaps[category]?.[label] || '#9E9E9E'
      }) || []
    },
    refreshData() {
      this.fetchFrameworks()
      this.fetchDashboardData()
      this.fetchRecentActivities()
    },
    
    clearFilters() {
      this.selectedFramework = ''
      this.selectedTimeRange = 'Last 6 Months'
      this.selectedCategory = 'All Categories'
      this.selectedPriority = 'All Priorities'
      this.fetchDashboardData()
    },
    
    // Navigation function to go back to AuditManagementView
    goBackToAuditManagement() {
      this.$router.push({ name: 'AuditManagement' })
    },
    
    // Helper method to get framework name by ID
    getFrameworkName(frameworkId) {
      const framework = this.frameworks.find(f => f.id == frameworkId)
      return framework ? framework.name : 'Unknown Framework'
    }
  }
}
</script>

<style>
@import './ComplianceDashboard.css';
</style> 