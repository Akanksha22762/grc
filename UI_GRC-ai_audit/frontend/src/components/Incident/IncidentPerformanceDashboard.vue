<template>
  <div class="dashboard-container">
    <div class="dashboard-header">
      <div class="dashboard-header-left">
        <button class="back-arrow-btn" @click="goBackToIncident" title="Back to Incident Management">
          <i class="fas fa-arrow-left"></i>
        </button>
        <h1>Incident Dashboard</h1>
      </div>
      <div class="header-actions">
        <button class="refresh-btn" @click="refreshData"><i class="fas fa-sync"></i></button>
        <button class="download-btn"><i class="fas fa-download"></i></button>
      </div>
    </div>
    
    <div class="metrics-grid">
      <!-- Total Incidents Card -->
      <div class="metric-card">
        <div class="metric-icon incident-icon">
          <i class="fas fa-exclamation-circle"></i>
        </div>
        <div class="metric-content">
          <h3>Total Incidents</h3>
          <div class="metric-value">
            <span class="number">{{ dashboardData.total_count || 0 }}</span>
          </div>
          <div class="metric-change">
            {{ dashboardData.change_percentage > 0 ? '+' : '' }}{{ dashboardData.change_percentage }}% from last period
          </div>
        </div>
      </div>
    
      <!-- Open Incidents Card -->
      <div class="metric-card">
        <div class="metric-icon open-icon">
          <i class="fas fa-clipboard-list"></i>
        </div>
        <div class="metric-content">
          <h3>Open Incidents</h3>
          <div class="metric-value">
            <span class="number">{{ dashboardData.status_counts.scheduled || 0 }}</span>
          </div>
          <div class="metric-change">
            Awaiting resolution
          </div>
        </div>
      </div>
        
      <!-- Rejected Card -->
      <div class="metric-card">
        <div class="metric-icon rejected-icon">
          <i class="fas fa-ban"></i>
        </div>
        <div class="metric-content">
          <h3>Rejected</h3>
          <div class="metric-value">
            <span class="number">{{ dashboardData.status_counts.rejected || 0 }}</span>
          </div>
          <div class="metric-change">
            Rejected incidents
          </div>
        </div>
      </div>
    
      <!-- Approved Card -->
      <div class="metric-card">
        <div class="metric-icon approved-icon">
          <i class="fas fa-check-circle"></i>
        </div>
        <div class="metric-content">
          <h3>Approved</h3>
          <div class="metric-value">
            <span class="number">{{ dashboardData.status_counts.approved || 0 }}</span>
          </div>
          <div class="metric-change">
            Approved incidents
          </div>
        </div>
      </div>
    </div>
    
    <!-- Framework Filter -->
    <div class="framework-filter">
      <div class="filter-header">
        <h3>Framework Filter</h3>
        <div class="filter-controls">
          <div class="filter-select">
            <label>Framework:</label>
            <select v-model="selectedFramework" @change="fetchDashboardData" :disabled="loadingFrameworks" :class="{ 'filter-active': selectedFramework }">
              <option value="">All Frameworks</option>
              <option v-if="loadingFrameworks" value="" disabled>Loading frameworks...</option>
              <option v-else v-for="framework in frameworks" :key="framework.id" :value="framework.id">
                {{ framework.name }}
              </option>
            </select>
            <span v-if="selectedFramework" class="filter-indicator">
              <i class="fas fa-filter"></i>
            </span>
          </div>
          <div class="filter-select">
            <label>Time Range:</label>
            <select v-model="selectedTimeRange" @change="fetchDashboardData">
              <option value="Last 6 Months">Last 6 Months</option>
              <option value="Last 3 Months">Last 3 Months</option>
              <option value="Last Month">Last Month</option>
              <option value="Last Week">Last Week</option>
            </select>
          </div>
          <div class="filter-select">
            <label>Category:</label>
            <select v-model="selectedCategory" @change="fetchDashboardData">
              <option value="All Categories">All Categories</option>
              <option value="Security">Security</option>
              <option value="Compliance">Compliance</option>
              <option value="Operational">Operational</option>
            </select>
          </div>
          <div class="filter-select">
            <label>Priority:</label>
            <select v-model="selectedPriority" @change="fetchDashboardData">
              <option value="All Priorities">All Priorities</option>
              <option value="High">High</option>
              <option value="Medium">Medium</option>
              <option value="Low">Low</option>
            </select>
          </div>
          <button class="clear-filters-btn" @click="clearFilters" title="Clear All Filters">
            <i class="fas fa-times"></i>
          </button>
        </div>
      </div>
    </div>
    
    <!-- Charts Grid - 2x2 Layout -->
    <div class="charts-grid">
      <!-- Chart 1: Incident vs Status (Donut Chart) -->
      <div class="chart-card">
        <div class="chart-header">
          <h2>Incident vs Status</h2>
          <div class="chart-icon">
            <i class="fas fa-chart-pie"></i>
          </div>
        </div>
        <div class="chart-container">
          <canvas id="statusChart"></canvas>
        </div>
      </div>
      
      <!-- Chart 2: Incident vs Origin (Bar Chart) -->
      <div class="chart-card">
        <div class="chart-header">
          <h2>Incident vs Origin</h2>
          <div class="chart-icon">
            <i class="fas fa-chart-bar"></i>
          </div>
        </div>
        <div class="chart-container">
          <canvas id="originChart"></canvas>
        </div>
      </div>
      
      <!-- Chart 3: Incident vs Risk Category (Line Chart) -->
      <div class="chart-card">
        <div class="chart-header">
          <h2>Incident vs Risk Category</h2>
          <div class="chart-icon">
            <i class="fas fa-chart-line"></i>
          </div>
        </div>
        <div class="chart-container">
          <canvas id="categoryChart"></canvas>
        </div>
      </div>
      
      <!-- Chart 4: Incident vs Risk Priority (Bar Chart) -->
      <div class="chart-card">
        <div class="chart-header">
          <h2>Incident vs Risk Priority</h2>
          <div class="chart-icon">
            <i class="fas fa-chart-bar"></i>
          </div>
        </div>
        <div class="chart-container">
          <canvas id="priorityChart"></canvas>
        </div>
      </div>
    </div>
    
    <!-- Recent Incidents Section -->
    <div class="recent-section">
      <div class="recent-activity">
        <div class="activity-header">
          <h2>Recent Incidents</h2>
          <button class="more-options"><i class="fas fa-ellipsis-v"></i></button>
        </div>
        <div class="activity-list">
          <div v-for="(incident, index) in recentIncidents" :key="index" class="activity-item">
            <div class="activity-icon" :class="incident.priority_class">
              <i :class="incident.icon"></i>
            </div>
            <div class="activity-details">
              <h4>{{ incident.IncidentTitle }}</h4>
              <p>{{ truncateDescription(incident.Description, 100) }}</p>
              <div class="activity-meta">
                <span class="activity-tag origin-tag">{{ incident.origin_text }}</span>
                <span v-if="incident.status_class" class="activity-tag status-tag" :class="incident.status_class">{{ incident.Status }}</span>
                <span class="activity-time">{{ formatDate(incident.CreatedAt) }}</span>
              </div>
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
import { incidentService } from '@/services/api'
import { PopupModal } from '@/modules/popup'
import { AccessUtils } from '@/utils/accessUtils'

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
  name: 'IncidentPerformanceDashboard',
  components: {
    PopupModal
  },
  data() {
    return {
      selectedFramework: '',
      selectedTimeRange: 'Last 6 Months',
      selectedCategory: 'All Categories',
      selectedPriority: 'All Priorities',
      frameworks: [],
      loadingFrameworks: false,
      api: {
        incidentService
      },
      dashboardData: {
        status_counts: {
          scheduled: 0,
          approved: 0,
          resolved: 0,
          rejected: 0
        },
        total_count: 0,
        change_percentage: 0,
        resolution_rate: 0
      },
      charts: {
        statusChart: null,
        originChart: null,
        categoryChart: null,
        priorityChart: null
      },
      chartData: {
        status: null,
        origin: null,
        category: null,
        priority: null
      },
      recentIncidents: []
    }
  },
  mounted() {
    this.fetchFrameworks()
    this.fetchDashboardData()
    this.fetchRecentIncidents()
  },
  beforeUnmount() {
    this.destroyAllCharts()
  },
  beforeRouteLeave(to, from, next) {
    this.destroyAllCharts()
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
        statusChart: null,
        originChart: null,
        categoryChart: null,
        priorityChart: null
      }
    },
    
    async fetchFrameworks() {
      try {
        this.loadingFrameworks = true
        console.log('🔍 Fetching frameworks...')
        const response = await this.api.incidentService.getIncidentFrameworks()
        console.log('✅ Frameworks API response:', response.data)
        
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
        
        console.log('✅ Processed frameworks:', this.frameworks)
      } catch (error) {
        console.error('❌ Error fetching frameworks:', error)
        console.error('❌ Error details:', error.response?.data || error.message)
        this.frameworks = []
      } finally {
        this.loadingFrameworks = false
      }
    },
    
    async fetchRecentIncidents() {
      try {
        const response = await this.api.incidentService.getRecentIncidents(3)
        if (response.data && response.data.success) {
          this.recentIncidents = response.data.incidents.map(incident => {
            // Add priority class and icon based on severity
            let priorityClass = 'medium'
            let icon = 'fas fa-exclamation-triangle'
            
            if (incident.RiskPriority) {
              const priority = incident.RiskPriority.toLowerCase();
              if (priority.includes('high')) {
                priorityClass = 'high'
                icon = 'fas fa-radiation'
              } else if (priority.includes('low')) {
                priorityClass = 'low'
                icon = 'fas fa-info-circle'
              }
            }
            
            // Add status class
            let statusClass = '';
            if (incident.Status) {
              const status = incident.Status.toLowerCase();
              if (status.includes('rejected')) {
                statusClass = 'rejected';
              } else if (status.includes('approved')) {
                statusClass = 'approved';
              } else if (status.includes('scheduled')) {
                statusClass = 'scheduled';
              }
            }
            
            // Add origin info
            let originText = incident.Origin || 'Unknown';
            
            return {
              ...incident,
              priority_class: priorityClass,
              status_class: statusClass,
              icon: icon,
              origin_text: originText
            }
          })
        } else {
          console.error('Failed to fetch recent incidents')
          this.recentIncidents = []
        }
      } catch (error) {
        console.error('Error fetching recent incidents:', error)
        
        // Check for access denied first
        if (AccessUtils.handleApiError(error)) {
          return
        }
        
        this.recentIncidents = []
      }
    },
        async fetchDashboardData() {
      try {
        console.log('Starting fetchDashboardData for incidents...')

        // Fetch dashboard summary data
        let dashboardResponse
        try {
          const dashboardRequest = {}
          
          // Add framework filter if selected
          if (this.selectedFramework) {
            dashboardRequest.framework_id = this.selectedFramework
            console.log('Applying framework filter to dashboard:', this.selectedFramework)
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
          dashboardResponse = await this.api.incidentService.getIncidentDashboard(dashboardRequest)
          console.log('Incident Dashboard API Response:', dashboardResponse.data)
        } catch (err) {
          console.error('Error fetching dashboard data:', err)
          if (AccessUtils.handleApiError(err)) {
            return
          }
          throw new Error(`Dashboard fetch failed: ${err.message}`)
        }

        // Fetch data for each chart
        const chartPromises = [
          this.fetchChartData('Status', 'doughnut'),
          this.fetchChartData('Origin', 'bar'),
          this.fetchChartData('RiskCategory', 'line'),
          this.fetchChartData('RiskPriority', 'bar')
        ]

        const [statusData, originData, categoryData, priorityData] = await Promise.all(chartPromises)

        if (dashboardResponse.data && dashboardResponse.data.success) {
          const summary = dashboardResponse.data.data?.summary || {}
          console.log('Dashboard summary data:', summary)
          
          this.dashboardData = {
            status_counts: summary.status_counts || {},
            total_count: summary.total_count || 0,
            change_percentage: summary.change_percentage || 0,
            resolution_rate: summary.resolution_rate || 0
          }
          
          // Update chart data
          this.chartData = {
            status: statusData,
            origin: originData,
            category: categoryData,
            priority: priorityData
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
        
        if (AccessUtils.handleApiError(error)) {
          return
        }
        
        // Set default values on error
        this.dashboardData = {
          status_counts: { scheduled: 0, approved: 0, rejected: 0 },
          total_count: 0,
          change_percentage: 0,
          resolution_rate: 0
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
          status: defaultChartData,
          origin: defaultChartData,
          category: defaultChartData,
          priority: defaultChartData
        }
        
        await this.$nextTick()
        this.updateAllCharts()
      }
    },
    async fetchChartData(yAxis, chartType) {
      try {
        const requestData = {
          xAxis: 'Time',
          yAxis: yAxis
        }
        
        // Add framework filter if selected (except for Origin chart)
        if (this.selectedFramework && yAxis !== 'Origin') {
          requestData.frameworkId = this.selectedFramework
          console.log(`Applying framework filter for ${yAxis} chart:`, this.selectedFramework)
        }
        
        // Add other filters (except for Origin chart)
        if (yAxis !== 'Origin') {
          if (this.selectedTimeRange && this.selectedTimeRange !== 'Last 6 Months') {
            requestData.timeRange = this.selectedTimeRange
          }
          
          if (this.selectedCategory && this.selectedCategory !== 'All Categories') {
            requestData.category = this.selectedCategory
          }
          
          if (this.selectedPriority && this.selectedPriority !== 'All Priorities') {
            requestData.priority = this.selectedPriority
          }
        }
        
        console.log(`Fetching ${yAxis} chart data with request:`, requestData)
        const response = await this.api.incidentService.getIncidentAnalytics(requestData)
        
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
      
      if (chartType === 'line') {
        defaultData.datasets[0].tension = 0.1
        defaultData.datasets[0].fill = false
      }
      
      return defaultData
    },
    updateAllCharts() {
      this.updateChart('statusChart', 'doughnut', this.chartData.status)
      this.updateChart('originChart', 'bar', this.chartData.origin)
      this.updateChart('categoryChart', 'line', this.chartData.category)
      this.updateChart('priorityChart', 'bar', this.chartData.priority)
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

      // Check if we have multiple datasets
      const hasMultipleDatasets = Array.isArray(chartData.datasets) && chartData.datasets.length > 1;
      
      let datasets;
      
      if (hasMultipleDatasets) {
        // Use the datasets as provided by the backend
        datasets = chartData.datasets.map((dataset, index) => {
          const colors = this.getColorForIndex(index);
          return {
            ...dataset,
            backgroundColor: colors.backgroundColor,
            borderColor: colors.borderColor,
            borderWidth: 1,
            tension: chartType === 'line' ? 0.1 : undefined,
            fill: chartType === 'line' ? false : undefined
          };
        });
      } else {
        // Single dataset with custom colors
        const dataset = {
          ...chartData.datasets[0],
          backgroundColor: this.getBackgroundColors(chartType, chartData.labels),
          borderColor: this.getBorderColors(chartType, chartData.labels),
          borderWidth: 1
        };

        if (chartType === 'line') {
          dataset.tension = 0.1;
          dataset.fill = false;
        }
        
        datasets = [dataset];
      }

      return {
        type: chartType,
        data: {
          labels: chartData.labels,
          datasets: datasets
        },
        options: this.getChartOptions(chartType)
      }
    },
    
    // Helper method to get color for multiple datasets
    getColorForIndex(index) {
      const colors = [
        { backgroundColor: 'rgba(255, 99, 132, 0.6)', borderColor: 'rgb(255, 99, 132)' },
        { backgroundColor: 'rgba(54, 162, 235, 0.6)', borderColor: 'rgb(54, 162, 235)' },
        { backgroundColor: 'rgba(255, 206, 86, 0.6)', borderColor: 'rgb(255, 206, 86)' },
        { backgroundColor: 'rgba(75, 192, 192, 0.6)', borderColor: 'rgb(75, 192, 192)' },
        { backgroundColor: 'rgba(153, 102, 255, 0.6)', borderColor: 'rgb(153, 102, 255)' },
        { backgroundColor: 'rgba(255, 159, 64, 0.6)', borderColor: 'rgb(255, 159, 64)' },
        { backgroundColor: 'rgba(199, 199, 199, 0.6)', borderColor: 'rgb(199, 199, 199)' }
      ];
      
      // Use modulo to cycle through colors if we have more datasets than colors
      return colors[index % colors.length];
    },
    getChartOptions(chartType) {
      const options = {
        responsive: true,
        maintainAspectRatio: false,
        animation: {
          duration: 500,
          easing: 'easeInOutQuad'
        },
        plugins: {
          legend: {
            display: ['pie', 'doughnut'].includes(chartType),
            position: 'top'
          },
          tooltip: {
            enabled: true,
            callbacks: {
              label: (context) => {
                if (['pie', 'doughnut'].includes(chartType)) {
                  const label = context.label || ''
                  const value = context.raw || 0
                  const total = context.chart.data.datasets[0].data.reduce((a, b) => a + b, 0)
                  const percentage = ((value / total) * 100).toFixed(1)
                  return `${label}: ${value} (${percentage}%)`
                }
                return `Count: ${context.raw}`
              }
            }
          }
        }
      }

             if (['bar', 'line'].includes(chartType)) {
         options.scales = {
           y: {
             beginAtZero: true,
             ticks: {
               stepSize: 1,
               precision: 0
             }
           }
         }
       }

      return options
    },

    getBackgroundColors(chartType, labels) {
      const colorMaps = {
        Status: {
          'Scheduled': 'rgba(255, 152, 0, 0.6)',
          'Approved': 'rgba(76, 175, 80, 0.6)',
          'Rejected': 'rgba(244, 67, 54, 0.6)',
          'Resolved': 'rgba(33, 150, 243, 0.6)'
        },
        Origin: {
          'Manual': 'rgba(33, 150, 243, 0.6)',
          'SIEM': 'rgba(156, 39, 176, 0.6)',
          'Audit Finding': 'rgba(255, 193, 7, 0.6)',
          'Other': 'rgba(121, 85, 72, 0.6)'
        },
        RiskCategory: {
          'Security': 'rgba(244, 67, 54, 0.6)',
          'Compliance': 'rgba(156, 39, 176, 0.6)',
          'Operational': 'rgba(255, 152, 0, 0.6)',
          'Financial': 'rgba(33, 150, 243, 0.6)',
          'Strategic': 'rgba(76, 175, 80, 0.6)',
          'Reputational': 'rgba(121, 85, 72, 0.6)'
        },
        RiskPriority: {
          'High': 'rgba(244, 67, 54, 0.6)',
          'Medium': 'rgba(255, 152, 0, 0.6)',
          'Low': 'rgba(76, 175, 80, 0.6)'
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

      // For line charts, use a single color
      if (chartType === 'line') {
        return 'rgba(54, 162, 235, 0.6)'
      }

      // For bar charts, map colors based on labels
      return labels?.map(label => {
        // Try to find the category based on the chart type
        let category = 'Status'
        if (chartType === 'bar') {
          // This is a simplified mapping - you might need to adjust based on your data
          category = 'Origin' // or 'RiskPriority' depending on the chart
        }
        
        return colorMaps[category]?.[label] || 'rgba(158, 158, 158, 0.6)'
      }) || []
    },
    getBorderColors(chartType, labels) {
      const colorMaps = {
        Status: {
          'Scheduled': '#FF9800',
          'Approved': '#4CAF50',
          'Rejected': '#F44336',
          'Resolved': '#2196F3'
        },
        Origin: {
          'Manual': '#2196F3',
          'SIEM': '#9C27B0',
          'Audit Finding': '#FFC107',
          'Other': '#795548'
        },
        RiskCategory: {
          'Security': '#F44336',
          'Compliance': '#9C27B0',
          'Operational': '#FF9800',
          'Financial': '#2196F3',
          'Strategic': '#4CAF50',
          'Reputational': '#795548'
        },
        RiskPriority: {
          'High': '#F44336',
          'Medium': '#FF9800',
          'Low': '#4CAF50'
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

      // For line charts, use a single color
      if (chartType === 'line') {
        return 'rgb(54, 162, 235)'
      }

      // For bar charts, map colors based on labels
      return labels?.map(label => {
        // Try to find the category based on the chart type
        let category = 'Status'
        if (chartType === 'bar') {
          // This is a simplified mapping - you might need to adjust based on your data
          category = 'Origin' // or 'RiskPriority' depending on the chart
        }
        
        return colorMaps[category]?.[label] || '#9E9E9E'
      }) || []
    },
    refreshData() {
      this.fetchFrameworks()
      this.fetchDashboardData()
      this.fetchRecentIncidents()
    },
    
    clearFilters() {
      this.selectedFramework = ''
      this.selectedTimeRange = 'Last 6 Months'
      this.selectedCategory = 'All Categories'
      this.selectedPriority = 'All Priorities'
      this.fetchDashboardData()
    },
    
    // Navigation function to go back to Incident Management
    goBackToIncident() {
      this.$router.push({ name: 'Incident' })
    },
    
    truncateDescription(text, maxLength) {
      if (!text) return '';
      return text.length > maxLength ? text.substring(0, maxLength) + '...' : text;
    },
    formatDate(dateString) {
      if (!dateString) return '';
      const date = new Date(dateString);
      
      // Check if it's today
      const today = new Date();
      if (date.toDateString() === today.toDateString()) {
        return 'Today, ' + date.toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'});
      }
      
      // Check if it's yesterday
      const yesterday = new Date();
      yesterday.setDate(yesterday.getDate() - 1);
      if (date.toDateString() === yesterday.toDateString()) {
        return 'Yesterday, ' + date.toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'});
      }
      
      // Otherwise return relative time
      const diffTime = Math.abs(today - date);
      const diffDays = Math.ceil(diffTime / (1000 * 60 * 60 * 24));
      
      if (diffDays < 7) {
        return diffDays + ' days ago';
      } else {
        return date.toLocaleDateString();
      }
    }
  }
}
</script>

<style>
@import './IncidentPerformanceDashboard.css';
</style>