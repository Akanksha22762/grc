<template>
  <div class="dashboard-container">
    <div class="dashboard-header">
      <div class="dashboard-header-left">
        <button class="back-arrow-btn" @click="goBackToAuditorDashboard" title="Back to Auditor Dashboard">
          <i class="fas fa-arrow-left"></i>
        </button>
        <h2 class="dashboard-heading">Auditor Dashboard</h2>
      </div>
      <div class="dashboard-actions">
        <button class="action-btn" @click="refreshData"><i class="fas fa-sync-alt"></i></button>
        <button class="action-btn"><i class="fas fa-download"></i></button>
      </div>
    </div>
    
    <!-- Performance Summary Cards -->


    <!-- Filters Section -->
    <div class="filters-section">
      <div class="filter-group">
        <label class="filter-label">Framework:</label>
        <select v-model="selectedFramework" @change="onFrameworkChange" class="filter-select">
          <option value="all">All Frameworks</option>
                    <option v-for="framework in frameworks" :key="framework.id" :value="framework.id">
                      {{ framework.name || framework.framework_name }}
                    </option>
                  </select>
                </div>
                
      <div class="filter-group">
        <label class="filter-label">Policy:</label>
        <select v-model="selectedPolicy" @change="onPolicyChange" class="filter-select">
          <option value="all">All Policies</option>
                    <option v-for="policy in policies" :key="policy.id" :value="policy.id">
                      {{ policy.name || policy.policy_name }}
                    </option>
                  </select>
      </div>
                </div>
                
    <!-- Charts Grid -->
    <div class="charts-grid">
      <!-- Category Distribution Line Chart -->
      <div class="chart-card">
        <div class="chart-header">
          <h3 class="chart-title">Category Distribution</h3>
          <div class="chart-icon">
            <i class="fas fa-chart-line"></i>
          </div>
        </div>
        <div class="chart-container">
          <div v-if="isLoading" class="chart-loading">
            <div class="spinner"></div>
            <span>Loading...</span>
          </div>
          <div v-else-if="error" class="chart-error">
            <i class="fas fa-exclamation-triangle"></i>
            <span>{{ error }}</span>
          </div>
          <div v-else>
            <LineChart :data="categoryData" :options="lineChartOptions" />
          </div>
                </div>
              </div>
              
      <!-- Status Distribution Donut Chart -->
      <div class="chart-card">
        <div class="chart-header">
          <h3 class="chart-title">Status Distribution</h3>
          <div class="chart-icon">
            <i class="fas fa-dot-circle"></i>
              </div>
        </div>
        <div class="chart-container">
          <div v-if="isLoading" class="chart-loading">
            <div class="spinner"></div>
            <span>Loading...</span>
          </div>
          <div v-else-if="error" class="chart-error">
            <i class="fas fa-exclamation-triangle"></i>
            <span>{{ error }}</span>
          </div>
          <div v-else>
            <Doughnut :data="statusData" :options="donutChartOptions" />
          </div>
        </div>
      </div>

      <!-- Completion Rate Bar Chart -->
      <div class="chart-card">
        <div class="chart-header">
          <h3 class="chart-title">Completion Rate</h3>
          <div class="chart-icon">
            <i class="fas fa-chart-bar"></i>
            </div>
          </div>
          <div class="chart-container">
            <div v-if="isLoading" class="chart-loading">
            <div class="spinner"></div>
            <span>Loading...</span>
            </div>
          <div v-else-if="error" class="chart-error">
            <i class="fas fa-exclamation-triangle"></i>
            <span>{{ error }}</span>
          </div>
          <div v-else>
            <Bar :data="completionData" :options="barChartOptions" />
          </div>
        </div>
      </div>

      <!-- Findings Distribution Horizontal Bar Chart -->
      <div class="chart-card">
        <div class="chart-header">
          <h3 class="chart-title">Findings Distribution</h3>
          <div class="chart-icon">
            <i class="fas fa-chart-bar"></i>
          </div>
        </div>
        <div class="chart-container">
          <div v-if="isLoading" class="chart-loading">
            <div class="spinner"></div>
            <span>Loading...</span>
          </div>
          <div v-else-if="error" class="chart-error">
            <i class="fas fa-exclamation-triangle"></i>
            <span>{{ error }}</span>
          </div>
          <div v-else>
            <Bar :data="findingsData" :options="horizontalBarChartOptions" />
          </div>
        </div>
      </div>

      <!-- Compliance Trend Line Chart -->
      <div class="chart-card">
        <div class="chart-header">
          <h3 class="chart-title">Compliance Trend</h3>
          <div class="chart-icon">
            <i class="fas fa-chart-line"></i>
          </div>
        </div>
        <div class="chart-container">
          <div v-if="isLoading" class="chart-loading">
            <div class="spinner"></div>
            <span>Loading...</span>
          </div>
          <div v-else-if="error" class="chart-error">
            <i class="fas fa-exclamation-triangle"></i>
            <span>{{ error }}</span>
          </div>
          <div v-else>
            <LineChart :data="complianceTrendData" :options="lineChartOptions" />
          </div>
        </div>
      </div>

      <!-- Department Performance Bar Chart -->
      <div class="chart-card">
        <div class="chart-header">
          <h3 class="chart-title">Department Performance</h3>
          <div class="chart-icon">
            <i class="fas fa-chart-bar"></i>
          </div>
        </div>
        <div class="chart-container">
          <div v-if="isLoading" class="chart-loading">
            <div class="spinner"></div>
            <span>Loading...</span>
          </div>
          <div v-else-if="error" class="chart-error">
            <i class="fas fa-exclamation-triangle"></i>
            <span>{{ error }}</span>
          </div>
          <div v-else>
            <Bar :data="departmentData" :options="barChartOptions" />
          </div>
        </div>
      </div>
    </div>

    <!-- Recent Activity Section -->
    <div class="recent-activity-section">
        <div class="activity-card">
          <div class="card-header">
            <h3>Recent Audit Activity</h3>
            <button class="card-action" @click="fetchRecentActivities">
              <i class="fas fa-sync-alt" :class="{ 'fa-spin': isLoadingActivities }"></i>
            </button>
          </div>
          <div v-if="isLoadingActivities && isEmpty(recentActivities)" class="activity-loading">
            <i class="fas fa-spinner fa-spin"></i>
            <span>Loading activities...</span>
          </div>
          <div v-else-if="isEmpty(filteredActivities)" class="activity-empty">
            <p>No recent activities found</p>
          </div>
          <div v-else class="activity-list">
            <div 
              v-for="(activity, index) in filteredActivities" 
              :key="index" 
              class="activity-item"
            >
              <div :class="['activity-icon', getActivityIconClass(activity.type)]">
                <i :class="getActivityIcon(activity.type)"></i>
              </div>
              <div class="activity-content">
                <div class="activity-title">{{ activity.title || 'Activity' }}</div>
                <div class="activity-desc">{{ activity.description || 'No description available' }}</div>
                <div class="activity-time">{{ activity.time_ago || 'Recently' }}</div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, reactive, watch, onMounted, computed } from 'vue'
import { useRouter } from 'vue-router'
import { Chart, ArcElement, BarElement, CategoryScale, LinearScale, PointElement, LineElement, Tooltip, Legend } from 'chart.js'
import { Doughnut, Bar, Line } from 'vue-chartjs'
import '@fortawesome/fontawesome-free/css/all.min.css'
import axios from 'axios'
import { AccessUtils } from '@/utils/accessUtils'
import { API_ENDPOINTS } from '../../config/api.js'

Chart.register(ArcElement, BarElement, CategoryScale, LinearScale, PointElement, LineElement, Tooltip, Legend)

export default {
  name: 'AuditorDashboard',
  components: {
    Doughnut,
    Bar,
    LineChart: Line
  },
  setup() {
    const router = useRouter()
    // Loading state
    const isLoading = ref(false)
    const isLoadingActivities = ref(false)
    const error = ref(null)

    // Filter data
    const frameworks = ref([])
    const policies = ref([])
    const selectedFramework = ref('all')
    const selectedPolicy = ref('all')

    // Audit Completion Rate data
    const auditCompletionData = reactive({
      current_month_rate: 0,
      previous_month_rate: 0,
      change_in_rate: 0,
      is_positive_change: true
    })

    // Total Audits data
    const totalAuditsData = reactive({
      total_current_month: 0,
      total_previous_month: 0,
      change_in_total: 0,
      is_positive_change: true
    })

    // Open Audits data
    const openAuditsData = reactive({
      open_this_week: 0,
      open_last_week: 0,
      change_in_open: 0,
      percent_change: 0,
      is_improvement: true
    })

    // Completed Audits data
    const completedAuditsData = reactive({
      this_week_count: 0,
      last_week_count: 0,
      change_in_completed: 0,
      percent_change: 0,
      is_improvement: true
    })

    // Chart Data Objects
    const categoryData = reactive({
      labels: ['Information Security', 'Data Protection', 'Risk Assessment', 'Access Control', 'Change Management'],
      datasets: [{
        label: 'Category Distribution',
        data: [86, 92, 78, 84, 73],
        fill: false,
        borderColor: '#4f6cff',
        backgroundColor: 'rgba(79, 108, 255, 0.1)',
        tension: 0.4,
        pointBackgroundColor: '#4f6cff',
        pointBorderColor: '#fff',
        pointBorderWidth: 2,
        pointRadius: 4,
        pointHoverRadius: 6
      }]
    })

    const statusData = reactive({
      labels: ['Completed', 'In Progress', 'Yet To Start', 'On Hold'],
      datasets: [{
        data: [53, 32, 15, 8],
        backgroundColor: ['#4ade80', '#fbbf24', '#f87171', '#8b5cf6'],
        borderWidth: 0,
        hoverOffset: 5
      }]
    })

    const completionData = reactive({
      labels: ['ISO 27001', 'NIST 800-53', 'GDPR', 'PCI DSS', 'HIPAA'],
      datasets: [{
        label: 'Completion Rate (%)',
        data: [85, 78, 92, 88, 76],
        backgroundColor: ['#4ade80', '#60a5fa', '#fbbf24', '#f87171', '#8b5cf6'],
        borderColor: ['#4ade80', '#60a5fa', '#fbbf24', '#f87171', '#8b5cf6'],
        borderWidth: 1,
        borderRadius: 4
      }]
    })

    const findingsData = reactive({
      labels: ['Critical', 'High', 'Medium', 'Low', 'Info'],
      datasets: [{
        label: 'Findings Count',
        data: [5, 12, 25, 18, 8],
        backgroundColor: ['#ef4444', '#f97316', '#eab308', '#22c55e', '#3b82f6'],
        borderColor: ['#ef4444', '#f97316', '#eab308', '#22c55e', '#3b82f6'],
        borderWidth: 1,
        borderRadius: 6,
        barPercentage: 0.5,
        categoryPercentage: 0.7
      }]
    })

    const complianceTrendData = reactive({
      labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul'],
      datasets: [{
        label: 'Compliance Rate (%)',
        data: [92, 90, 88, 86, 89, 91, 93],
        fill: false,
        borderColor: '#10b981',
        backgroundColor: 'rgba(16, 185, 129, 0.1)',
        tension: 0.4,
        pointBackgroundColor: '#10b981',
        pointBorderColor: '#fff',
        pointBorderWidth: 2,
        pointRadius: 4,
        pointHoverRadius: 6
      }]
    })

    const departmentData = reactive({
      labels: ['IT', 'HR', 'Finance', 'Operations', 'Legal'],
      datasets: [{
        label: 'Audit Score',
        data: [88, 75, 82, 79, 91],
        backgroundColor: ['#4f6cff', '#10b981', '#f59e0b', '#ef4444', '#8b5cf6'],
        borderColor: ['#4f6cff', '#10b981', '#f59e0b', '#ef4444', '#8b5cf6'],
        borderWidth: 1,
        borderRadius: 4
      }]
    })

    // Recent activities data
    const recentActivities = ref([])

    // Fetch Audit Completion Rate data
    const fetchAuditCompletionRate = async () => {
      try {
        const response = await axios.get(API_ENDPOINTS.AUDIT_COMPLETION_RATE)
        if (response.data) {
          auditCompletionData.current_month_rate = response.data.current_month_rate
          auditCompletionData.previous_month_rate = response.data.previous_month_rate
          auditCompletionData.change_in_rate = response.data.change_in_rate
          auditCompletionData.is_positive_change = response.data.is_positive_change
        }
      } catch (error) {
        console.error('Error fetching audit completion rate:', error)
        if (AccessUtils.handleApiError(error, 'audit completion rate access')) {
          return
        }
      }
    }

    // Fetch Total Audits data
    const fetchTotalAudits = async () => {
      try {
        const response = await axios.get(API_ENDPOINTS.AUDIT_TOTAL_AUDITS)
        if (response.data) {
          totalAuditsData.total_current_month = response.data.total_current_month
          totalAuditsData.total_previous_month = response.data.total_previous_month
          totalAuditsData.change_in_total = response.data.change_in_total
          totalAuditsData.is_positive_change = response.data.is_positive_change
        }
      } catch (error) {
        console.error('Error fetching total audits:', error)
        if (AccessUtils.handleApiError(error, 'audit total audits access')) {
          return
        }
      }
    }

    // Fetch Open Audits data
    const fetchOpenAudits = async () => {
      try {
        const response = await axios.get(API_ENDPOINTS.AUDIT_OPEN_AUDITS)
        if (response.data) {
          openAuditsData.open_this_week = response.data.open_this_week
          openAuditsData.open_last_week = response.data.open_last_week
          openAuditsData.change_in_open = response.data.change_in_open
          openAuditsData.percent_change = response.data.percent_change
          openAuditsData.is_improvement = response.data.is_improvement
        }
      } catch (error) {
        console.error('Error fetching open audits:', error)
        if (AccessUtils.handleApiError(error, 'audit open audits access')) {
          return
        }
      }
    }

    // Fetch Completed Audits data
    const fetchCompletedAudits = async () => {
      try {
        const response = await axios.get(API_ENDPOINTS.AUDIT_COMPLETED_AUDITS)
        if (response.data) {
          completedAuditsData.this_week_count = response.data.this_week_count
          completedAuditsData.last_week_count = response.data.last_week_count
          completedAuditsData.change_in_completed = response.data.change_in_completed
          completedAuditsData.percent_change = response.data.percent_change
          completedAuditsData.is_improvement = response.data.is_improvement
        }
      } catch (error) {
        console.error('Error fetching completed audits:', error)
        if (AccessUtils.handleApiError(error, 'audit completed audits access')) {
          return
        }
      }
    }

    // Fetch frameworks for dropdown
    const fetchFrameworks = async () => {
      try {
        console.log('Fetching frameworks...')
        const response = await axios.get(API_ENDPOINTS.COMPLIANCE_ALL_POLICIES_FRAMEWORKS)
        console.log('Frameworks response:', response.data)
        if (response.data && Array.isArray(response.data)) {
          frameworks.value = response.data
          console.log('Frameworks loaded:', frameworks.value)
        } else {
          frameworks.value = []
          console.log('No frameworks data or invalid format')
        }
      } catch (error) {
        console.error('Error fetching frameworks:', error)
        // Add fallback data for testing
        frameworks.value = [
          { id: 1, name: 'ISO 27001', framework_name: 'ISO 27001' },
          { id: 2, name: 'NIST 800-53', framework_name: 'NIST 800-53' },
          { id: 3, name: 'GDPR', framework_name: 'GDPR' },
          { id: 4, name: 'PCI DSS', framework_name: 'PCI DSS' },
          { id: 5, name: 'HIPAA', framework_name: 'HIPAA' }
        ]
        console.log('Using fallback frameworks data')
      }
    }

    // Fetch policies for selected framework
    const fetchPolicies = async (frameworkId) => {
      try {
        console.log('Fetching policies for framework:', frameworkId)
        const response = await axios.get(API_ENDPOINTS.COMPLIANCE_ALL_POLICIES_POLICIES, {
          params: { framework_id: frameworkId }
        })
        console.log('Policies response:', response.data)
        if (response.data && Array.isArray(response.data)) {
          policies.value = response.data
          console.log('Policies loaded:', policies.value)
        } else {
          policies.value = []
          console.log('No policies data or invalid format')
        }
      } catch (error) {
        console.error('Error fetching policies:', error)
        // Add fallback data for testing
        policies.value = [
          { id: 1, name: 'Information Security Policy', policy_name: 'Information Security Policy' },
          { id: 2, name: 'Incident Response Policy', policy_name: 'Incident Response Policy' },
          { id: 3, name: 'Access Control Policy', policy_name: 'Access Control Policy' },
          { id: 4, name: 'Data Protection Policy', policy_name: 'Data Protection Policy' },
          { id: 5, name: 'Risk Management Policy', policy_name: 'Risk Management Policy' }
        ]
        console.log('Using fallback policies data')
      }
    }

    // Handle framework selection
    const onFrameworkChange = async () => {
      console.log('Framework changed to:', selectedFramework.value)
      selectedPolicy.value = 'all'
      
      if (selectedFramework.value && selectedFramework.value !== 'all') {
        await fetchPolicies(selectedFramework.value)
        } else {
        policies.value = []
      }
      
      updateAllCharts()
    }

    // Handle policy selection
    const onPolicyChange = () => {
      console.log('Policy changed to:', selectedPolicy.value)
      updateAllCharts()
    }

    // Update all charts with current filters
    const updateAllCharts = async () => {
      try {
      isLoading.value = true
      
        // Update Category Chart
        await updateCategoryChart()
        
        // Update Status Chart
        await updateStatusChart()
        
        // Update Completion Chart
        await updateCompletionChart()
        
        // Update Findings Chart
        await updateFindingsChart()
        
        // Update Compliance Trend Chart
        await updateComplianceTrendChart()
        
        // Update Department Chart
        await updateDepartmentChart()
        
      } catch (err) {
        console.error('Error updating charts:', err)
        error.value = 'Failed to update charts'
      } finally {
        isLoading.value = false
      }
    }

    // Update Category Chart
    const updateCategoryChart = async () => {
      try {
        // Simulate API call with filters
        const mockData = {
          'all': [86, 92, 78, 84, 73],
          '1': [90, 88, 82, 79, 85], // ISO 27001
          '2': [85, 90, 75, 87, 80], // NIST 800-53
          '3': [88, 94, 80, 86, 78], // GDPR
          '4': [82, 89, 76, 83, 81], // PCI DSS
          '5': [84, 87, 79, 85, 77]  // HIPAA
        }
        
        const data = mockData[selectedFramework.value] || mockData['all']
        categoryData.datasets[0].data = data
        
      } catch (err) {
        console.error('Error updating category chart:', err)
      }
    }

    // Update Status Chart
    const updateStatusChart = async () => {
      try {
        // Simulate API call with filters
        const mockData = {
          'all': [53, 32, 15, 8],
          '1': [60, 25, 12, 3], // ISO 27001
          '2': [48, 35, 18, 5], // NIST 800-53
          '3': [65, 28, 10, 2], // GDPR
          '4': [55, 30, 14, 4], // PCI DSS
          '5': [50, 33, 16, 6]  // HIPAA
        }
        
        const data = mockData[selectedFramework.value] || mockData['all']
        statusData.datasets[0].data = data
        
      } catch (err) {
        console.error('Error updating status chart:', err)
      }
    }

    // Update Completion Chart
    const updateCompletionChart = async () => {
      try {
        // Simulate API call with filters
        const mockData = {
          'all': [85, 78, 92, 88, 76],
          '1': [88, 82, 90, 85, 80], // ISO 27001
          '2': [82, 75, 88, 86, 74], // NIST 800-53
          '3': [90, 85, 94, 89, 82], // GDPR
          '4': [86, 80, 89, 87, 78], // PCI DSS
          '5': [84, 77, 91, 88, 75]  // HIPAA
        }
        
        const data = mockData[selectedFramework.value] || mockData['all']
        completionData.datasets[0].data = data
        
      } catch (err) {
        console.error('Error updating completion chart:', err)
      }
    }

    // Update Findings Chart
    const updateFindingsChart = async () => {
      try {
        // Simulate API call with filters
        const mockData = {
          'all': [5, 12, 25, 18, 8],
          '1': [3, 10, 22, 16, 6], // ISO 27001
          '2': [6, 14, 28, 20, 10], // NIST 800-53
          '3': [2, 8, 20, 14, 5], // GDPR
          '4': [4, 11, 24, 17, 7], // PCI DSS
          '5': [7, 15, 30, 22, 12]  // HIPAA
        }
        
        const data = mockData[selectedFramework.value] || mockData['all']
        findingsData.datasets[0].data = data
        
      } catch (err) {
        console.error('Error updating findings chart:', err)
      }
    }

    // Update Compliance Trend Chart
    const updateComplianceTrendChart = async () => {
      try {
        // Simulate API call with filters
        const mockData = {
          'all': [92, 90, 88, 86, 89, 91, 93],
          '1': [94, 92, 90, 88, 91, 93, 95], // ISO 27001
          '2': [90, 88, 86, 84, 87, 89, 91], // NIST 800-53
          '3': [95, 93, 91, 89, 92, 94, 96], // GDPR
          '4': [91, 89, 87, 85, 88, 90, 92], // PCI DSS
          '5': [89, 87, 85, 83, 86, 88, 90]  // HIPAA
        }
        
        const data = mockData[selectedFramework.value] || mockData['all']
        complianceTrendData.datasets[0].data = data
        
      } catch (err) {
        console.error('Error updating compliance trend chart:', err)
      }
    }

    // Update Department Chart
    const updateDepartmentChart = async () => {
      try {
        // Simulate API call with filters
        const mockData = {
          'all': [88, 75, 82, 79, 91],
          '1': [90, 78, 85, 82, 93], // ISO 27001
          '2': [86, 72, 80, 77, 89], // NIST 800-53
          '3': [92, 80, 87, 84, 95], // GDPR
          '4': [88, 76, 83, 80, 92], // PCI DSS
          '5': [85, 73, 81, 78, 90]  // HIPAA
        }
        
        const data = mockData[selectedFramework.value] || mockData['all']
        departmentData.datasets[0].data = data
        
      } catch (err) {
        console.error('Error updating department chart:', err)
      }
    }

    // Fetch recent activities
    const fetchRecentActivities = async () => {
      isLoadingActivities.value = true
      try {
        const response = await axios.get(API_ENDPOINTS.AUDIT_RECENT_ACTIVITIES)
        if (response.data) {
          recentActivities.value = response.data
        } else {
          recentActivities.value = []
        }
      } catch (error) {
        console.error('Error fetching recent activities:', error)
        
        // Add default activities for better user experience even when API fails
        recentActivities.value = [
          {
            type: 'completed',
            audit_id: 0,
            title: 'Sample Activity',
            description: 'Recent activities will appear here',
            time_ago: 'Recently'
          },
          {
            type: 'review',
            audit_id: 0,
            title: 'Review Activity',
            description: 'Sample review activity',
            time_ago: 'Recently'
          },
          {
            type: 'due',
            audit_id: 0,
            title: 'Due Date Approaching',
            description: 'Sample upcoming deadline',
            time_ago: 'Soon'
          }
        ]
      } finally {
        isLoadingActivities.value = false
      }
    }

    // Refresh all dashboard data
    const refreshData = async () => {
      isLoading.value = true
      try {
        await Promise.all([
          fetchAuditCompletionRate(),
          fetchTotalAudits(),
          fetchOpenAudits(),
          fetchCompletedAudits(),
          updateAllCharts(),
          fetchRecentActivities()
        ])
      } catch (error) {
        console.error('Error refreshing dashboard data:', error)
      } finally {
        isLoading.value = false
      }
    }

    // Fetch data on component mount
    onMounted(() => {
      refreshData()
      fetchFrameworks()
    })

    // Watch for filter changes
    watch([selectedFramework, selectedPolicy], () => {
      updateAllCharts()
    })

    // Chart options
    const lineChartOptions = {
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: { 
          display: false
        },
        tooltip: {
          mode: 'index',
          intersect: false,
          backgroundColor: 'rgba(255, 255, 255, 0.95)',
          titleColor: '#1f2937',
          bodyColor: '#4b5563',
          borderColor: '#d1d5db',
          borderWidth: 1,
          padding: 12,
          boxPadding: 6,
          bodyFont: { size: 12 },
          titleFont: { size: 13, weight: 'bold' },
          cornerRadius: 8
        }
      },
      scales: {
        y: {
          beginAtZero: true,
          grid: {
            display: true,
            color: '#e5e7eb',
            lineWidth: 1
          },
          border: {
            display: true,
            color: '#d1d5db',
            width: 1
          },
          ticks: {
            font: { size: 11 },
            color: '#374151',
            padding: 8
          }
        },
        x: {
          grid: {
            display: false
          },
          border: {
            display: true,
            color: '#d1d5db',
            width: 1
          },
          ticks: {
            font: { size: 11 },
            color: '#374151',
            maxRotation: 45,
            minRotation: 0,
            padding: 8
          }
        }
      },
      animation: {
        duration: 1000,
        easing: 'easeOutQuart'
      },
      elements: {
        point: {
          radius: 4,
          hoverRadius: 6,
          borderWidth: 2,
          borderColor: '#ffffff'
        },
        line: {
          borderWidth: 2,
          tension: 0.4
        }
      }
    }
    
    const donutChartOptions = {
      cutout: '70%',
      plugins: {
        legend: { 
          display: false
        },
        tooltip: {
          backgroundColor: 'rgba(255, 255, 255, 0.95)',
          titleColor: '#1f2937',
          bodyColor: '#4b5563',
          borderColor: '#d1d5db',
          borderWidth: 1,
          padding: 12,
          boxPadding: 6,
          bodyFont: { size: 12 },
          titleFont: { size: 13, weight: 'bold' },
          cornerRadius: 8
        }
      },
      maintainAspectRatio: false,
      animation: {
        animateRotate: true,
        animateScale: true,
        duration: 1000,
        easing: 'easeOutCubic'
      }
    }
    
    const barChartOptions = {
      plugins: { 
        legend: { 
          display: false
        },
        tooltip: {
          mode: 'index',
          intersect: false,
          backgroundColor: 'rgba(255, 255, 255, 0.95)',
          titleColor: '#1f2937',
          bodyColor: '#4b5563',
          borderColor: '#d1d5db',
          borderWidth: 1,
          padding: 12,
          boxPadding: 6,
          bodyFont: { size: 12 },
          titleFont: { size: 13, weight: 'bold' },
          cornerRadius: 8
        }
      },
      responsive: true,
      maintainAspectRatio: false,
      scales: {
        x: { 
          stacked: false, 
          grid: { 
            display: false 
          },
          border: {
            display: true,
            color: '#d1d5db',
            width: 1
          },
          ticks: { 
            color: '#374151', 
            font: { size: 11 },
            maxRotation: 45,
            minRotation: 0,
            padding: 8
          }
        },
        y: { 
          stacked: false, 
          grid: { 
            color: '#e5e7eb',
            lineWidth: 1
          },
          border: {
            display: true,
            color: '#d1d5db',
            width: 1
          },
          ticks: { 
            color: '#374151', 
            font: { size: 11 },
            padding: 8
          },
          beginAtZero: true
        }
      },
      animation: {
        duration: 1000,
        easing: 'easeInOutQuart'
      },
      elements: {
        bar: {
          borderRadius: 4,
          borderSkipped: false
        }
      }
    }
    
    const horizontalBarChartOptions = {
      indexAxis: 'y',
      plugins: {
        legend: { 
          display: false
        },
        tooltip: {
          mode: 'index',
          intersect: false,
          backgroundColor: 'rgba(255, 255, 255, 0.95)',
          titleColor: '#1f2937',
          bodyColor: '#4b5563',
          borderColor: '#d1d5db',
          borderWidth: 1,
          padding: 12,
          boxPadding: 6,
          bodyFont: { size: 12 },
          titleFont: { size: 13, weight: 'bold' },
          cornerRadius: 8
        }
      },
      scales: {
        x: {
          beginAtZero: true,
          grid: { 
            color: '#e5e7eb',
            lineWidth: 1
          },
          border: {
            display: true,
            color: '#d1d5db',
            width: 1
          },
          ticks: { 
            color: '#374151', 
            font: { size: 11 },
            padding: 8
          },
          stacked: false
        },
        y: {
          grid: { 
            display: false 
          },
          border: {
            display: true,
            color: '#d1d5db',
            width: 1
          },
          ticks: { 
            color: '#374151', 
            font: { size: 11 },
            padding: 8
          },
          stacked: false
        }
      },
      maintainAspectRatio: false,
      animation: {
        duration: 1000,
        easing: 'easeInOutQuart'
      },
      elements: {
        bar: {
          borderRadius: 4,
          borderSkipped: false
        }
      }
    }

    // Helper function to get activity icon
    const getActivityIcon = (type) => {
      switch(type) {
        case 'completed': return 'fas fa-check-circle'
        case 'review': return 'fas fa-sync-alt'
        case 'due': return 'fas fa-exclamation-circle'
        default: return 'fas fa-info-circle'
      }
    }

    // Helper function to get activity icon class
    const getActivityIconClass = (type) => {
      switch(type) {
        case 'completed': return ''
        case 'review': return 'update'
        case 'due': return 'alert'
        default: return ''
      }
    }

    // Helper function to safely check if an array is empty
    const isEmpty = (arr) => {
      return !arr || !Array.isArray(arr) || arr.length === 0;
    }

    // Computed property for filtered activities
    const filteredActivities = computed(() => {
      if (!recentActivities.value || !Array.isArray(recentActivities.value)) {
        return [];
      }
      return recentActivities.value.filter(activity => activity !== null && activity !== undefined);
    })

    // Navigation function to go back to AuditorDashboard
    const goBackToAuditorDashboard = () => {
      router.push({ name: 'AuditorDashboard' })
    }

    return {
      isLoading,
      isLoadingActivities,
      error,
      auditCompletionData,
      totalAuditsData,
      openAuditsData,
      completedAuditsData,
      recentActivities,
      refreshData,
      fetchRecentActivities,
      getActivityIcon,
      getActivityIconClass,
      isEmpty,
      categoryData,
      statusData,
      completionData,
      findingsData,
      complianceTrendData,
      departmentData,
      lineChartOptions,
      donutChartOptions,
      barChartOptions,
      horizontalBarChartOptions,
      filteredActivities,
      frameworks,
      policies,
      selectedFramework,
      selectedPolicy,
      onFrameworkChange,
      onPolicyChange,
      goBackToAuditorDashboard
    }
  }
}
</script>

<style scoped>
@import './UserDashboard.css';

.loading-overlay {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(255, 255, 255, 0.9);
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  z-index: 1000;
}

.spinner {
  width: 40px;
  height: 40px;
  border: 3px solid #f3f3f3;
  border-top: 3px solid #4f6cff;
  border-radius: 50%;
  animation: spin 1s linear infinite;
  margin-bottom: 1rem;
}

@keyframes spin {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}

.error-message {
  background-color: #fee2e2;
  border: 1px solid #ef4444;
  color: #b91c1c;
  padding: 1rem;
  margin: 1rem;
  border-radius: 0.5rem;
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.retry-btn {
  background-color: #b91c1c;
  color: white;
  border: none;
  padding: 0.5rem 1rem;
  border-radius: 0.25rem;
  cursor: pointer;
  transition: background-color 0.2s;
}

.retry-btn:hover {
  background-color: #991b1b;
}

.activity-meta {
  display: flex;
  justify-content: space-between;
  font-size: 0.8rem;
  color: #666;
  margin-top: 0.25rem;
}

.activity-author {
  color: #4f6cff;
  font-weight: 500;
}
</style> 