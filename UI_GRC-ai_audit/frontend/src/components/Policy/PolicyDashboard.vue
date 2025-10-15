<template>
  <div class="dashboard-container">
    <div v-if="error" class="error-message">
      {{ error }}
      <button @click="fetchDashboardData" class="retry-btn">Retry</button>
    </div>

    <div v-if="loading" class="loading-overlay">
      <div class="spinner"></div>
      <span>Loading dashboard data...</span>
    </div>

    <div v-else>
    <div class="dashboard-header">
      <div class="dashboard-header-left">
        <button class="back-arrow-btn" @click="navigateToAllPolicies" title="Back to All Policies">
          <i class="fas fa-arrow-left"></i>
        </button>
        <h1>Policy Dashboard</h1>
      </div>
      <div class="header-actions">
        <button class="refresh-btn" @click="fetchDashboardData" title="Refresh"><i class="fas fa-sync"></i></button>
        <button class="download-btn" title="Download"><i class="fas fa-download"></i></button>
      </div>
    </div>
    
    <!-- Summary Tabs -->
    <div class="summary-tabs">
      <button 
        class="summary-tab" 
        :class="{ active: activeTab === 'approval' }"
        @click="activeTab = 'approval'"
      >
        <div class="summary-tab-icon">
          <i class="fas fa-chart-line"></i>
        </div>
        <div class="summary-tab-content">
          <div class="summary-tab-label">Approval Rate</div>
          <div class="summary-tab-value">{{ dashboardData.approval_rate }}%</div>
          <div class="summary-tab-trend positive">
            <i class="fas fa-arrow-up"></i>
            Based on {{ dashboardData.total_policies }} policies
          </div>
        </div>
      </button>
      
      <button 
        class="summary-tab" 
        :class="{ active: activeTab === 'policies' }"
        @click="activeTab = 'policies'"
      >
        <div class="summary-tab-icon">
          <i class="fas fa-file-alt"></i>
        </div>
        <div class="summary-tab-content">
          <!-- Show Active Policies as Main Value -->
          <div class="summary-tab-label">Active Policies</div>
          <div class="summary-tab-value">{{ dashboardData.active_policies }}</div>

          <!-- Total Policies as Trend below -->
          <div class="summary-tab-trend neutral">
            <i class="fas fa-layer-group"></i>
            {{ dashboardData.total_policies }} total policies
          </div>
        </div>
      </button>


      
      <button 
        class="summary-tab" 
        :class="{ active: activeTab === 'subpolicies' }"
        @click="activeTab = 'subpolicies'"
      >
        <div class="summary-tab-icon">
          <i class="fas fa-clipboard-list"></i>
        </div>
        <div class="summary-tab-content">
          <div class="summary-tab-label">Active SubPolicies</div>
          <div class="summary-tab-value">{{ dashboardData.active_subpolicies }}</div>
          <div class="summary-tab-trend neutral">
            <i class="fas fa-layer-group"></i>
            {{ dashboardData.total_subpolicies }} total subpolicies
          </div>
        </div>
      </button>
      
      <button 
        class="summary-tab" 
        :class="{ active: activeTab === 'approval_time' }"
        @click="activeTab = 'approval_time'"
      >
        <div class="summary-tab-icon">
          <i class="fas fa-clock"></i>
        </div>
        <div class="summary-tab-content">
          <div class="summary-tab-label">Avg. Approval Time</div>
          <div class="summary-tab-value">{{ avgApprovalTime }} days</div>
          <div class="summary-tab-trend">
            <i class="fas fa-history"></i>
            Time to approve
          </div>
        </div>
      </button>
    </div>

    <!-- Filters Section -->
    <div class="filters-section">
      <div class="filter-group">
        <label class="filter-label">Framework:</label>
        <select v-model="selectedFramework" @change="onFrameworkChange" class="filter-select">
                  <option value="all">All Frameworks</option>
                  <option v-for="framework in frameworks" :key="framework.id" :value="framework.id">
                    {{ framework.name }}
                  </option>
                </select>
      </div>
      
      <div class="filter-group">
        <label class="filter-label">Policy:</label>
        <select v-model="selectedPolicy" @change="onPolicyChange" class="filter-select">
                  <option value="all">All Policies</option>
                  <option v-for="policy in policies" :key="policy.id" :value="policy.id">
                    {{ policy.name }}
                  </option>
                </select>
      </div>
    </div>

    <!-- Charts Grid -->
    <div class="charts-grid">
      <!-- Active/Inactive Donut Chart -->
      <div class="chart-card">
        <div class="chart-header">
          <h3 class="chart-title">Active/Inactive Distribution</h3>
          <div class="chart-icon">
            <i class="fas fa-dot-circle"></i>
              </div>
            </div>
        <div class="chart-container">
          <div v-if="loading" class="chart-loading">
            <div class="spinner"></div>
            <span>Loading...</span>
          </div>
          <div v-else-if="error" class="chart-error">
            <i class="fas fa-exclamation-triangle"></i>
            <span>{{ error }}</span>
          </div>
          <div v-else>
            <Doughnut :data="activeInactiveData" :options="donutChartOptions" />
          </div>
        </div>
      </div>

      <!-- Category Distribution Line Chart -->
      <div class="chart-card">
        <div class="chart-header">
          <h3 class="chart-title">Category Distribution</h3>
          <div class="chart-icon">
            <i class="fas fa-chart-line"></i>
            </div>
          </div>
          <div class="chart-container">
            <div v-if="loading" class="chart-loading">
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

      <!-- Status Distribution Bar Chart -->
      <div class="chart-card">
        <div class="chart-header">
          <h3 class="chart-title">Status Distribution</h3>
          <div class="chart-icon">
            <i class="fas fa-chart-bar"></i>
          </div>
        </div>
        <div class="chart-container">
          <div v-if="loading" class="chart-loading">
            <div class="spinner"></div>
            <span>Loading...</span>
          </div>
          <div v-else-if="error" class="chart-error">
            <i class="fas fa-exclamation-triangle"></i>
            <span>{{ error }}</span>
          </div>
          <div v-else>
            <Bar :data="statusData" :options="barChartOptions" />
          </div>
        </div>
      </div>
      
      <!-- Department Distribution Bar Chart -->
      <div class="chart-card">
        <div class="chart-header">
          <h3 class="chart-title">Department Distribution</h3>
          <div class="chart-icon">
            <i class="fas fa-chart-bar"></i>
          </div>
        </div>
        <div class="chart-container">
          <div v-if="loading" class="chart-loading">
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
            <h3>Recent Activity</h3>
            <button class="card-action"><i class="fas fa-ellipsis-v"></i></button>
          </div>
          <div class="activity-list">
              <div v-for="(activity, index) in recentActivity" :key="index" class="activity-item">
                <div class="activity-icon" :class="getActivityIconClass(activity.type)">
                  <i :class="activity.icon || 'fas fa-plus-circle'"></i>
            </div>
              <div class="activity-content">
                  <div class="activity-title">{{ activity.title || 'Policy Activity' }}</div>
                  <div class="activity-desc">{{ activity.name || activity.PolicyName }}</div>
                  <div class="activity-meta">
                    <span class="activity-author">{{ activity.created_by || activity.CreatedBy }}</span>
                    <span class="activity-time">{{ new Date(activity.date || activity.CreatedDate).toLocaleDateString() }}</span>
            </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import dashboardService from '@/services/dashboardService';
import { ref, reactive, watch, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { Chart, ArcElement, BarElement, CategoryScale, LinearScale, PointElement, LineElement, Tooltip, Legend } from 'chart.js'
import { Doughnut, Bar, Line as LineChart } from 'vue-chartjs'

import '@fortawesome/fontawesome-free/css/all.min.css'

Chart.register(ArcElement, BarElement, CategoryScale, LinearScale, PointElement, LineElement, Tooltip, Legend)

export default {
  name: 'PolicyDashboard',
  components: {
    Doughnut,
    Bar,
    LineChart
  },
  setup() {
    const router = useRouter()
    const showPolicyDetails = ref(true)
    const selectedFramework = ref('all')
    const selectedPolicy = ref('all')
    const frameworks = ref([])
    const policies = ref([])
    const dashboardData = ref({
      total_policies: 0,
      total_subpolicies: 0,
      active_policies: 0,
      inactive_policies: 0,
      active_subpolicies: 0,
      approval_rate: 0,
      policies: []
    })
    const recentActivity = ref([])
    const avgApprovalTime = ref(0)
    const statusDistribution = ref([])
    const reviewerWorkload = ref([])
    const loading = ref(true)
    const error = ref(null)
    const activeTab = ref('approval')

    // Chart data objects
    const activeInactiveData = reactive({
      labels: ['Active', 'Inactive'],
      datasets: [{
        data: [0, 0],
        backgroundColor: ['#10B981', '#EF4444'],
        borderWidth: 0,
        hoverOffset: 5
      }]
    })

    const categoryData = reactive({
      labels: [],
      datasets: [{
        label: 'Category Distribution',
        data: [],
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
      labels: [],
      datasets: [{
        label: 'Status Distribution',
        data: [],
        backgroundColor: ['#10B981', '#EF4444', '#3B82F6', '#F59E0B', '#8B5CF6'],
        borderColor: ['#10B981', '#EF4444', '#3B82F6', '#F59E0B', '#8B5CF6'],
        borderWidth: 1,
        borderRadius: 4
      }]
    })

    const departmentData = reactive({
      labels: [],
      datasets: [{
        label: 'Department Distribution',
        data: [],
        backgroundColor: ['#4f6cff', '#10B981', '#F59E0B', '#EF4444', '#8B5CF6', '#06B6D4'],
        borderColor: ['#4f6cff', '#10B981', '#F59E0B', '#EF4444', '#8B5CF6', '#06B6D4'],
        borderWidth: 1,
        borderRadius: 4
      }]
    })

    // Chart options
    const donutChartOptions = {
      cutout: '70%',
      plugins: {
        legend: { 
          display: true,
          position: 'bottom',
          labels: {
            padding: 20,
            usePointStyle: true,
            font: { size: 11 }
          }
        },
        tooltip: {
          callbacks: {
            label: function(context) {
              const value = context.raw || 0;
              const total = context.dataset.data.reduce((acc, val) => acc + val, 0);
              const percentage = Math.round((value / total) * 100);
              return `${context.label}: ${value} (${percentage}%)`;
            }
          }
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

    const lineChartOptions = {
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: { display: false },
        tooltip: {
          callbacks: {
            label: function(context) {
              return `${context.label}: ${context.raw}`;
            }
          }
        }
      },
      scales: {
        y: {
          beginAtZero: true,
          grid: {
            display: true,
            color: 'rgba(0,0,0,0.05)'
          },
          ticks: {
            font: { size: 11 },
            beginAtZero: true
          }
        },
        x: {
          grid: {
            display: false
          },
          ticks: {
            font: { size: 11 },
            maxRotation: 45,
            minRotation: 0
          }
        }
      },
      animation: {
        duration: 1500,
        easing: 'easeOutQuart'
      }
    }

    const barChartOptions = {
      plugins: { 
        legend: { display: false },
        tooltip: {
          callbacks: {
            label: function(context) {
              return `${context.label}: ${context.raw}`;
            }
          }
        }
      },
      responsive: true,
      maintainAspectRatio: false,
      scales: {
        x: { 
          stacked: false, 
          grid: { display: false },
          ticks: { 
            color: '#222', 
            font: { size: 10 },
            maxRotation: 45,
            minRotation: 0
          }
        },
        y: { 
          stacked: false, 
          grid: { color: 'rgba(0,0,0,0.05)' },
          ticks: { 
            color: '#222', 
            font: { size: 10 },
            beginAtZero: true
          }
        }
      },
      animation: {
        duration: 1000,
        easing: 'easeInOutQuart'
      }
    }

    // Fetch frameworks for dropdown
    const fetchFrameworks = async () => {
      try {
        const response = await dashboardService.getAllFrameworks()
        console.log('Raw frameworks response:', response.data)
        
        let frameworksData = []
        if (response.data && Array.isArray(response.data)) {
          frameworksData = response.data
        } else if (response.data && response.data.frameworks) {
          frameworksData = response.data.frameworks
        } else if (response.data && response.data.data) {
          frameworksData = response.data.data
        }
        
        frameworks.value = frameworksData.map(fw => ({
          id: fw.id || fw.FrameworkId,
          name: fw.name || fw.FrameworkName,
          category: fw.category || fw.Category || '',
          status: fw.status || fw.ActiveInactive || '',
          description: fw.description || fw.FrameworkDescription || ''
        }))
        
        console.log('Processed frameworks:', frameworks.value)
      } catch (err) {
        console.error('Error fetching frameworks:', err)
        frameworks.value = []
      }
    }

    // Fetch policies for dropdown
    const fetchPolicies = async (frameworkId = null) => {
      try {
        let response
        if (frameworkId && frameworkId !== 'all') {
          response = await dashboardService.getPoliciesByFramework(frameworkId)
        } else {
          response = await dashboardService.getAllPolicies()
        }
        
        console.log('Raw policies response:', response.data)
        
        let policiesData = []
        if (response.data && Array.isArray(response.data)) {
          policiesData = response.data
        } else if (response.data && response.data.policies) {
          policiesData = response.data.policies
        } else if (response.data && response.data.data) {
          policiesData = response.data.data
        }
        
        policies.value = policiesData.map(policy => ({
          id: policy.id || policy.PolicyId,
          name: policy.name || policy.PolicyName,
          category: policy.category || policy.Department || '',
          status: policy.status || policy.ActiveInactive || '',
          description: policy.description || policy.PolicyDescription || ''
        }))
        
        console.log('Processed policies:', policies.value)
      } catch (err) {
        console.error('Error fetching policies:', err)
        policies.value = []
      }
    }

    // Handle framework selection
    const onFrameworkChange = () => {
      console.log('Framework changed to:', selectedFramework.value)
      selectedPolicy.value = 'all'
      
      if (selectedFramework.value && selectedFramework.value !== 'all') {
        fetchPolicies(selectedFramework.value)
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
        loading.value = true
        
        // Update Active/Inactive Chart
        await updateActiveInactiveChart()
        
        // Update Category Chart
        await updateCategoryChart()
        
        // Update Status Chart
        await updateStatusChart()
        
        // Update Department Chart
        await updateDepartmentChart()
        
      } catch (err) {
        console.error('Error updating charts:', err)
        error.value = 'Failed to update charts'
      } finally {
        loading.value = false
      }
    }

    // Update Active/Inactive Chart
    const updateActiveInactiveChart = async () => {
      try {
        const params = { x_axis: 'framework', y_axis: 'activeInactive' }
          
          if (selectedFramework.value && selectedFramework.value !== 'all') {
          params.framework_id = selectedFramework.value
        }
        
        if (selectedPolicy.value && selectedPolicy.value !== 'all') {
          params.policy_id = selectedPolicy.value
        }
        
        const response = await dashboardService.getPolicyAnalytics(params)
        const data = response.data
        
        // Process active/inactive data
        const activeCount = data.find(item => item.label === 'Active')?.value || 0
        const inactiveCount = data.find(item => item.label === 'Inactive')?.value || 0
        
        activeInactiveData.datasets[0].data = [activeCount, inactiveCount]
        
      } catch (err) {
        console.error('Error updating active/inactive chart:', err)
        activeInactiveData.datasets[0].data = [0, 0]
      }
    }

    // Update Category Chart
    const updateCategoryChart = async () => {
      try {
        const params = { x_axis: 'framework', y_axis: 'category' }
          
          if (selectedFramework.value && selectedFramework.value !== 'all') {
          params.framework_id = selectedFramework.value
          }
          
          if (selectedPolicy.value && selectedPolicy.value !== 'all') {
          params.policy_id = selectedPolicy.value
        }
        
        const response = await dashboardService.getPolicyAnalytics(params)
        const data = response.data
        
        const labels = data.map(item => item.label || 'Unknown')
        const values = data.map(item => item.value || 0)
        
        categoryData.labels = labels
        categoryData.datasets[0].data = values
        
      } catch (err) {
        console.error('Error updating category chart:', err)
        categoryData.labels = ['No Data']
        categoryData.datasets[0].data = [0]
      }
    }

    // Update Status Chart
    const updateStatusChart = async () => {
      try {
        const params = { x_axis: 'framework', y_axis: 'status' }
        
        if (selectedFramework.value && selectedFramework.value !== 'all') {
          params.framework_id = selectedFramework.value
        }
        
        if (selectedPolicy.value && selectedPolicy.value !== 'all') {
          params.policy_id = selectedPolicy.value
        }
        
        const response = await dashboardService.getPolicyAnalytics(params)
        const data = response.data
        
        const labels = data.map(item => item.label || 'Unknown')
        const values = data.map(item => item.value || 0)
        
        statusData.labels = labels
        statusData.datasets[0].data = values
        
      } catch (err) {
        console.error('Error updating status chart:', err)
        statusData.labels = ['No Data']
        statusData.datasets[0].data = [0]
      }
    }

    // Update Department Chart
    const updateDepartmentChart = async () => {
      try {
        const params = { x_axis: 'framework', y_axis: 'department' }
        
        if (selectedFramework.value && selectedFramework.value !== 'all') {
          params.framework_id = selectedFramework.value
        }
        
        if (selectedPolicy.value && selectedPolicy.value !== 'all') {
          params.policy_id = selectedPolicy.value
        }
        
        const response = await dashboardService.getPolicyAnalytics(params)
        const data = response.data
        
        const labels = data.map(item => item.label || 'Unknown')
        const values = data.map(item => item.value || 0)
        
        departmentData.labels = labels
        departmentData.datasets[0].data = values
        
      } catch (err) {
        console.error('Error updating department chart:', err)
        departmentData.labels = ['No Data']
        departmentData.datasets[0].data = [0]
      }
    }

    // Fetch all dashboard data
    const fetchDashboardData = async () => {
      try {
        loading.value = true
        error.value = null

        const [
          summaryRes,
          statusRes,
          activityRes,
          approvalTimeRes,
          workloadRes
        ] = await Promise.all([
          dashboardService.getDashboardSummary(),
          dashboardService.getPolicyStatusDistribution(),
          dashboardService.getRecentPolicyActivity(),
          dashboardService.getAvgApprovalTime(),
          dashboardService.getReviewerWorkload()
        ])

        dashboardData.value = summaryRes.data
        statusDistribution.value = statusRes.data
        recentActivity.value = activityRes.data
        avgApprovalTime.value = approvalTimeRes.data.average_days
        reviewerWorkload.value = workloadRes.data

        // Fetch frameworks and policies for dropdowns
        await fetchFrameworks()
        await fetchPolicies()

        // Update all charts with default values
        await updateAllCharts()
      } catch (err) {
        console.error('Error fetching dashboard data:', err)
        error.value = 'Failed to load dashboard data'
      } finally {
        loading.value = false
      }
    }

    // Watch for filter changes
    watch([selectedFramework, selectedPolicy], () => {
      updateAllCharts()
    })

    // Fetch data on component mount
    onMounted(() => {
      fetchDashboardData()
    })

    // Navigation function to go back to All Policies
    const navigateToAllPolicies = () => {
      router.push({ name: 'AllPolicies' })
    }

    const getActivityIconClass = (activityType) => {
      switch (activityType) {
        case 'policy_created':
          return 'create';
        case 'policy_approved':
          return 'approved';
        case 'framework_created':
          return 'create';
        case 'framework_approved':
          return 'approved';
        default:
          return '';
      }
    };

    return {
      dashboardData,
      recentActivity,
      avgApprovalTime,
      loading,
      error,
      activeInactiveData,
      categoryData,
      statusData,
      departmentData,
      donutChartOptions,
      lineChartOptions,
      barChartOptions,
      showPolicyDetails,
      fetchDashboardData,
      activeTab,
      getActivityIconClass,
      frameworks,
      policies,
      selectedFramework,
      selectedPolicy,
      onFrameworkChange,
      onPolicyChange,
      navigateToAllPolicies
    }
  }
}
</script>

<style scoped>
@import './PolicyDashboard.css';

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