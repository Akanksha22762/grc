<template>
  <div class="kpi-dashboard" :class="{ 'fullscreen': isFullscreen }">
    <!-- Fullscreen Toggle Button -->
    <div class="fullscreen-controls">
      <button 
        @click="toggleFullscreen" 
        class="fullscreen-toggle"
        :title="isFullscreen ? 'Exit Fullscreen' : 'Enter Fullscreen'"
      >
        <span v-if="!isFullscreen">⛶</span>
        <span v-else>⛶</span>
        {{ isFullscreen ? 'Exit Fullscreen' : 'Fullscreen' }}
      </button>
    </div>

    <!-- Two Section Layout: Charts (Left) + Numbers (Right) -->
    <div class="kpi-sections">
      <!-- Left Section: Charts -->
      <div class="charts-section">
        <!-- Maturity Level Chart -->
        <div class="kpi-card maturity-card">
          <div class="kpi-header">
            <h3 class="kpi-title">Maturity Level Distribution</h3>
          </div>

          <div v-if="error" class="error-message">
            {{ error }}
            <button @click="fetchMaturityData">Retry</button>
          </div>

          <div v-else>
            <div class="kpi-chart">
              <Bar
                v-if="chartData && chartData.datasets && chartData.datasets.length && chartData.labels && chartData.labels.length"
                :data="chartData"
                :options="chartOptions"
              />
            </div>

            <div class="maturity-grid">
              <div 
                v-for="level in maturityLevels" 
                :key="level"
                class="maturity-item"
              >
                <div class="maturity-color" :class="level.toLowerCase()"></div>
                <span class="maturity-label">{{ level }}</span>
                <span class="maturity-count">{{ getMaturityCount(level) }}</span>
              </div>
            </div>

            <div class="total-count">
              Total Active & Approved: {{ getTotalCompliances() }}
            </div>
          </div>
        </div>



        <!-- On-Time Mitigation Rate -->
        <div class="kpi-card ontime-mitigation-card">
          <div class="kpi-header">
            <h3 class="kpi-title">On-Time Mitigation Rate</h3>
          </div>

          <div v-if="ontimeMitigationError" class="error-message">
            {{ ontimeMitigationError }}
            <button @click="fetchOntimeMitigationData">Retry</button>
          </div>

          <div v-else class="ontime-mitigation-content">
            <div class="ontime-percentage-circle" :class="{ 'high-rate': ontimeMitigationData.on_time_percentage >= 70 }">
              <div class="percentage-value">{{ Math.round(ontimeMitigationData.on_time_percentage) }}%</div>
              <div class="percentage-label">On Time</div>
            </div>
            
            <div class="ontime-stats">
              <div class="ontime-stat-item">
                <div class="stat-value">{{ ontimeMitigationData.completed_on_time }}</div>
                <div class="stat-label">On Time</div>
              </div>
              <div class="ontime-stat-item">
                <div class="stat-value">{{ ontimeMitigationData.completed_late }}</div>
                <div class="stat-label">Late</div>
              </div>
              <div class="ontime-stat-item">
                <div class="stat-value">{{ ontimeMitigationData.total_completed }}</div>
                <div class="stat-label">Total</div>
              </div>
            </div>
          </div>
        </div>

        <!-- Non-Compliance Repetitions Chart -->
        <div class="kpi-card repetitions-card">
          <div class="kpi-header">
            <h3 class="kpi-title">Non-Compliance Repetitions</h3>
          </div>

          <div v-if="repetitionsError" class="error-message">
            {{ repetitionsError }}
            <button @click="fetchRepetitionsData">Retry</button>
          </div>

          <div v-else>
            <div class="repetitions-chart-container">
              <Bar
                v-if="repetitionsChartData && repetitionsChartData.datasets && repetitionsChartData.datasets.length && repetitionsChartData.labels && repetitionsChartData.labels.length"
                :data="repetitionsChartData"
                :options="repetitionsChartOptions"
              />
            </div>
            <div class="repetitions-stats">
              <div class="repetition-stat-item">
                <div class="repetition-stat-value">
                  {{ repetitionsData.total_items }}
                </div>
                <div class="repetition-stat-label">
                  Total Items
                </div>
              </div>
              <div class="repetition-stat-item">
                <div class="repetition-stat-value">
                  {{ repetitionsData.max_repetitions }}
                </div>
                <div class="repetition-stat-label">
                  Max Repetitions
                </div>
              </div>
              <div class="repetition-stat-item">
                <div class="repetition-stat-value">
                  {{ repetitionsData.avg_repetitions }}
                </div>
                <div class="repetition-stat-label">
                  Avg Repetitions
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- Controls Distribution Chart -->
        <div class="kpi-card automated-controls-card">
          <div class="kpi-header">
            <h3 class="kpi-title">Controls Distribution</h3>
          </div>

          <div v-if="automatedError" class="error-message">
            {{ automatedError }}
            <button @click="fetchAutomatedCount">Retry</button>
          </div>

          <div v-else>
            <div class="automated-chart-container">
              <Pie
                v-if="automatedChartData && automatedChartData.datasets && automatedChartData.datasets.length && automatedChartData.labels && automatedChartData.labels.length"
                :data="automatedChartData"
                :options="automatedChartOptions"
              />
            </div>
            <div class="automated-stats">
              <div class="stat-item">
                <div class="stat-value automated-stat">
                  {{ (automatedData?.automated_percentage ?? 0) }}%
                </div>
                <div class="stat-label">
                  Automated
                </div>
              </div>
              <div class="stat-item">
                <div class="stat-value manual-stat">
                  {{ (automatedData?.manual_percentage ?? 0) }}%
                </div>
                <div class="stat-label">
                  Manual
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- Compliance Status Overview Chart -->
        <div class="kpi-card status-overview-card">
          <div class="kpi-header">
            <h3 class="kpi-title">Compliance Status Overview</h3>
          </div>

          <div v-if="statusOverviewError" class="error-message">
            {{ statusOverviewError }}
            <button @click="fetchStatusOverview">Retry</button>
          </div>

          <div v-else class="status-overview-content">
            <div class="status-chart-container">
              <Doughnut
                v-if="statusOverviewChartData && statusOverviewChartData.datasets && statusOverviewChartData.datasets.length"
                :data="statusOverviewChartData"
                :options="statusOverviewChartOptions"
              />
            </div>
            <div class="status-stats">
              <div 
                v-for="(count, status) in statusOverviewData.counts" 
                :key="status"
                class="status-stat-item"
                :class="status.toLowerCase().replace(' ', '-')"
              >
                <div class="status-stat-value">{{ count }}</div>
                <div class="status-stat-label">{{ status }}</div>
                <div class="status-stat-percentage">{{ (statusOverviewData?.percentages?.[status] ?? 0) }}%</div>
              </div>
            </div>
          </div>
        </div>

        <!-- Non-Compliance Count Chart -->
        <div class="kpi-card non-compliance-card">
          <div class="kpi-header">
            <h3 class="kpi-title">Non-Compliance Count</h3>
          </div>

          <div v-if="nonComplianceError" class="error-message">
            {{ nonComplianceError }}
            <button @click="fetchNonComplianceCount">Retry</button>
          </div>

          <div v-else>
            <div class="non-compliance-chart-container">
              <Doughnut
                v-if="nonComplianceChartData && nonComplianceChartData.datasets && nonComplianceChartData.datasets.length && nonComplianceChartData.labels && nonComplianceChartData.labels.length"
                :data="nonComplianceChartData"
                :options="nonComplianceChartOptions"
              />
            </div>
            <div class="non-compliance-summary">
              <div class="total-count">
                <div class="count-value">{{ nonComplianceData.total_non_compliance_count }}</div>
                <div class="count-label">Total Non-Compliant Items</div>
              </div>
              <div class="framework-count">
                <div class="count-value">{{ nonComplianceData.framework_count }}</div>
                <div class="count-label">Frameworks</div>
              </div>
            </div>
          </div>
        </div>




      </div>

      <!-- Non-Compliant Incidents Row - Full Width with Split Layout -->
      <div class="incidents-row">
        <div class="kpi-card non-compliant-incidents-card">
          <div class="kpi-header">
            <h3 class="kpi-title">Non-Compliant Incidents</h3>
            <div class="period-selector">
              <select v-model="selectedPeriod" @change="fetchNonCompliantIncidents" class="period-dropdown">
                <option value="week">Last 7 Days</option>
                <option value="month">Last 30 Days</option>
                <option value="quarter">Last 3 Months</option>
                <option value="year">Last 12 Months</option>
              </select>
            </div>
          </div>

          <div v-if="nonCompliantIncidentsError" class="error-message">
            {{ nonCompliantIncidentsError }}
            <button @click="fetchNonCompliantIncidents">Retry</button>
          </div>

          <div v-else class="non-compliant-incidents-content">
            <!-- Left Section: Chart -->
            <div class="incidents-chart-section">
              <div class="incidents-chart-container">
                <Bar
                  v-if="nonCompliantIncidentsChartData && nonCompliantIncidentsChartData.datasets && nonCompliantIncidentsChartData.datasets.length && nonCompliantIncidentsChartData.labels && nonCompliantIncidentsChartData.labels.length"
                  :data="nonCompliantIncidentsChartData"
                  :options="nonCompliantIncidentsChartOptions"
                />
              </div>
              <div class="incidents-summary">
                <div class="incidents-count">
                  <div class="count-value">{{ nonCompliantIncidentsData.non_compliant_count }}</div>
                  <div class="count-label">Non-Compliant Incidents</div>
                  <div class="count-period">{{ nonCompliantIncidentsData.period }}</div>
                  <div class="count-change" :class="{ 'positive': nonCompliantIncidentsData.percentage_change.startsWith('+'), 'negative': !nonCompliantIncidentsData.percentage_change.startsWith('+') }">
                    {{ nonCompliantIncidentsData.percentage_change }}
                    <span class="change-label">vs previous period</span>
                  </div>
                </div>
                <div class="unique-incidents">
                  <div class="unique-value">{{ nonCompliantIncidentsData.unique_compliance_items }}</div>
                  <div class="unique-label">Unique Items</div>
                </div>
              </div>
            </div>

            <!-- Right Section: Table -->
            <div class="incidents-table-section">
              <div class="top-incidents" v-if="nonCompliantIncidentsData.top_non_compliant_items.length > 0">
                <div class="top-incidents-header">Top Non-Compliant Items</div>
                <div class="top-incident-item" 
                     v-for="(item, index) in nonCompliantIncidentsData.top_non_compliant_items.slice(0, 5)" 
                     :key="item.compliance_id"
                     :class="getCriticalityClass(item.criticality)">
                  <div class="incident-rank">{{ index + 1 }}</div>
                  <div class="incident-details">
                    <div class="incident-description">{{ truncateText(item.description, 70) }}</div>
                    <div class="incident-meta">
                      <span class="incident-criticality">{{ item.criticality }}</span>
                      <span class="incident-count">{{ item.count }} occurrences</span>
                    </div>
                  </div>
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
import { Bar, Pie, Doughnut} from 'vue-chartjs'
import { complianceService } from '@/services/api'
import AccessUtils from '@/utils/accessUtils'
import {
  Chart as ChartJS,
  Title,
  Tooltip,
  Legend,
  BarElement,
  CategoryScale,
  LinearScale,
  ArcElement,
  PointElement,
  LineElement
} from 'chart.js'

ChartJS.register(
  Title,
  Tooltip,
  Legend,
  BarElement,
  CategoryScale,
  LinearScale,
  ArcElement,
  PointElement,
  LineElement
)

// Keep default animations to avoid rare runtime errors in some environments
// Disable Chart.js animations globally to prevent race conditions with mount/unmount
ChartJS.defaults.animation = false
ChartJS.defaults.animations = { colors: false, numbers: false }
ChartJS.defaults.responsiveAnimationDuration = 0

export default {
  name: 'ComplianceKPI',
  components: {
    Bar,
    Pie,
    Doughnut
  },
  data() {
    return {
      loading: false,
      error: null,
      maturityLevels: ['Initial', 'Developing', 'Defined', 'Managed', 'Optimizing'],
      maturityData: null,
      chartData: null,
      chartOptions: {
        responsive: true,
        maintainAspectRatio: false,
        animation: false,
        plugins: {
          legend: {
            display: false
          },
          tooltip: {
            backgroundColor: 'rgba(255, 255, 255, 0.95)',
            titleColor: '#1e293b',
            bodyColor: '#475569',
            borderColor: '#e2e8f0',
            borderWidth: 1,
            padding: 8,
            titleFont: {
              size: 13
            },
            bodyFont: {
              size: 12
            },
            callbacks: {
              label: function(context) {
                return `Count: ${context.raw}`;
              }
            }
          }
        },
        scales: {
          y: {
            beginAtZero: true,
            grid: {
              display: true,
              color: '#f1f5f9',
              drawBorder: false
            },
            ticks: {
              precision: 0,
              color: '#64748b',
              font: {
                size: 11
              }
            }
          },
          x: {
            grid: {
              display: false
            },
            ticks: {
              color: '#64748b',
              font: {
                size: 10
              }
            }
          }
        }
      },
      nonComplianceLoading: false,
      nonComplianceError: null,
      nonComplianceData: {
        total_non_compliance_count: 0,
        framework_breakdown: [],
        framework_count: 0
      },
      nonComplianceChartData: null,
      nonComplianceChartOptions: {
        responsive: true,
        maintainAspectRatio: false,
        cutout: '65%',
        radius: '90%',
        animation: false,
        plugins: {
          legend: {
            display: false
          },
          tooltip: {
            backgroundColor: 'rgba(255, 255, 255, 0.95)',
            titleColor: '#1e293b',
            bodyColor: '#475569',
            borderColor: '#e2e8f0',
            borderWidth: 1,
            padding: 12,
            boxPadding: 6,
            usePointStyle: true,
            callbacks: {
              label: function(context) {
                const value = context.raw;
                const total = context.dataset.data.reduce((a, b) => a + b, 0);
                const percentage = ((value / total) * 100).toFixed(1);
                return [
                  `${context.label}: ${value}`,
                  `Percentage: ${percentage}%`
                ];
              }
            }
          }
        },
      },
      automatedLoading: false,
      automatedError: null,
      automatedData: { automated_percentage: 0, manual_percentage: 0 },
      automatedChartData: null,
      automatedChartOptions: {
        responsive: true,
        maintainAspectRatio: false,
        animation: false,
        plugins: {
          legend: {
            display: false
          },
          tooltip: {
            backgroundColor: 'rgba(255, 255, 255, 0.95)',
            titleColor: '#1e293b',
            bodyColor: '#475569',
            borderColor: '#e2e8f0',
            borderWidth: 1,
            padding: 8,
            callbacks: {
              label: function(context) {
                return `${context.label}: ${context.raw}%`;
              }
            }
          }
        }
      },
      repetitionsLoading: false,
      repetitionsError: null,
      repetitionsData: { total_items: 0, max_repetitions: 0, avg_repetitions: 0, distribution: [] },
      repetitionsChartData: null,
      repetitionsChartOptions: {
        responsive: true,
        maintainAspectRatio: false,
        animation: false,
        plugins: {
          legend: {
            display: false
          },
          tooltip: {
            backgroundColor: 'rgba(255, 255, 255, 0.95)',
            titleColor: '#1e293b',
            bodyColor: '#475569',
            borderColor: '#e2e8f0',
            borderWidth: 1,
            padding: 8,
            callbacks: {
              label: function(context) {
                return `Occurrences: ${context.raw}`;
              }
            }
          }
        },
        scales: {
          y: {
            beginAtZero: true,
            title: {
              display: true,
              text: 'Number of Items',
              color: '#64748b'
            },
            ticks: {
              precision: 0,
              color: '#64748b'
            }
          },
          x: {
            title: {
              display: true,
              text: 'Number of Repetitions',
              color: '#64748b'
            },
            ticks: {
              color: '#64748b'
            }
          }
        }
      },
      ontimeMitigationLoading: false,
      ontimeMitigationError: null,
      ontimeMitigationData: {
        on_time_percentage: 0,
        total_completed: 0,
        completed_on_time: 0,
        completed_late: 0
      },
      statusOverviewLoading: false,
      statusOverviewError: null,
      statusOverviewData: {
        counts: {},
        percentages: {},
        total: 0
      },
      statusOverviewChartData: null,
      statusOverviewChartOptions: {
        responsive: true,
        maintainAspectRatio: false,
        cutout: '75%',
        radius: '90%',
        animation: false,
        plugins: {
          legend: {
            display: false
          },
          tooltip: {
            backgroundColor: 'rgba(255, 255, 255, 0.95)',
            titleColor: '#1e293b',
            bodyColor: '#475569',
            borderColor: '#e2e8f0',
            borderWidth: 1,
            padding: 12,
            boxPadding: 6,
            usePointStyle: true,
            callbacks: {
              label: function(context) {
                const value = context.raw;
                const dataset = context.dataset;
                const label = context.label;
                return [
                  `${label}: ${value.toFixed(1)}%`,
                  `Count: ${dataset.data[context.dataIndex]}`
                ];
              }
            }
          }
        },
      },
      reputationalLoading: false,
      reputationalError: null,
      reputationalData: {
        impact_counts: {},
        impact_percentages: {},
        timeline_data: {
          dates: [],
          low: [],
          medium: [],
          high: []
        },
        total_risks: 0
      },
      reputationalChartData: null,
      reputationalChartOptions: {
        responsive: true,
        maintainAspectRatio: false,
        animation: false,
        plugins: {
          legend: {
            display: true,
            position: 'top',
            labels: {
              usePointStyle: true,
              padding: 20,
              font: {
                size: 12
              }
            }
          },
          tooltip: {
            backgroundColor: 'rgba(255, 255, 255, 0.95)',
            titleColor: '#1e293b',
            bodyColor: '#475569',
            borderColor: '#e2e8f0',
            borderWidth: 1,
            padding: 12,
            usePointStyle: true,
            callbacks: {
              label: function(context) {
                return `${context.dataset.label}: ${context.raw}`;
              }
            }
          }
        },
        scales: {
          x: {
            grid: {
              display: false
            },
            ticks: {
              font: {
                size: 12
              },
              color: '#64748b'
            }
          },
          y: {
            beginAtZero: true,
            grid: {
              color: '#f1f5f9'
            },
            ticks: {
              precision: 0,
              stepSize: 1,
              font: {
                size: 12
              },
              color: '#64748b'
            },
            title: {
              display: true,
              text: 'Number of Risks',
              color: '#64748b',
              font: {
                size: 12,
                weight: 'normal'
              }
            }
          }
        }
      },
      remediationCostLoading: false,
      remediationCostError: null,
      remediationCostData: {
        cost_summary: {
          total_cost: 0,
          average_cost: 0
        },
        category_chart: {
          labels: [],
          values: []
        }
      },
      remediationCostChartData: null,
      remediationCostChartOptions: {
        responsive: true,
        maintainAspectRatio: false,
        animation: false,
        plugins: {
          legend: {
            display: true,
            position: 'top',
            labels: {
              usePointStyle: true,
              padding: 20,
              font: {
                size: 12
              }
            }
          },
          tooltip: {
            backgroundColor: 'rgba(255, 255, 255, 0.95)',
            titleColor: '#1e293b',
            bodyColor: '#475569',
            borderColor: '#e2e8f0',
            borderWidth: 1,
            padding: 12,
            usePointStyle: true,
            callbacks: {
              label: function(context) {
                return `$${context.raw.toLocaleString('en-US')}`;
              }
            }
          }
        },
        scales: {
          x: {
            grid: {
              display: false
            },
            ticks: {
              font: {
                size: 12
              },
              color: '#64748b'
            }
          },
          y: {
            beginAtZero: true,
            grid: {
              color: '#f1f5f9'
            },
            ticks: {
              callback: function(value) {
                return '$' + value.toLocaleString('en-US');
              },
              font: {
                size: 12
              },
              color: '#64748b'
            },
            title: {
              display: true,
              text: 'Remediation Cost ($)',
              color: '#64748b',
              font: {
                size: 12,
                weight: 'normal'
              }
            }
          }
        }
      },
      // Non-Compliant Incidents data
      selectedPeriod: 'month',
      nonCompliantIncidentsLoading: false,
      nonCompliantIncidentsError: null,
      nonCompliantIncidentsData: {
        non_compliant_count: 0,
        period: 'Last 30 Days',
        percentage_change: '0%',
        unique_compliance_items: 0,
        top_non_compliant_items: [],
        trend_data: {
          labels: [],
          values: []
        }
      },
      nonCompliantIncidentsChartData: null,
      nonCompliantIncidentsChartOptions: {
        responsive: true,
        maintainAspectRatio: false,
        animation: false,
        plugins: {
          legend: {
            display: false
          },
          tooltip: {
            backgroundColor: 'rgba(255, 255, 255, 0.95)',
            titleColor: '#1e293b',
            bodyColor: '#475569',
            borderColor: '#e2e8f0',
            borderWidth: 1,
            padding: 12,
            usePointStyle: true,
            callbacks: {
              label: function(context) {
                return `Incidents: ${context.raw}`;
              }
            }
          }
        },
        scales: {
          x: {
            grid: {
              display: false
            },
            ticks: {
              maxRotation: 45,
              minRotation: 45,
              callback: function(value) {
                // Format date for display
                const date = new Date(this.getLabelForValue(value));
                return date.toLocaleDateString('en-US', {
                  month: 'short',
                  day: 'numeric'
                });
              },
              font: {
                size: 10
              },
              color: '#64748b'
            }
          },
          y: {
            beginAtZero: true,
            grid: {
              color: '#f1f5f9'
            },
            ticks: {
              precision: 0,
              font: {
                size: 11
              },
              color: '#64748b'
            },
            title: {
              display: true,
              text: 'Number of Incidents',
              color: '#64748b',
              font: {
                size: 12,
                weight: 'normal'
              }
            }
          }
        }
      },
      // Sidebar state management
      sidebarObserver: null,
      // Fullscreen state
      isFullscreen: false
    }
  },
  methods: {
    async fetchMaturityData() {
      this.loading = true;
      this.error = null;
      try {
        const response = await complianceService.getMaturityLevelKPI();
        console.log('Maturity Level Response:', response);
        if (response.data && response.data.success) {
          this.maturityData = response.data.data;
          this.updateChartData();
        } else {
          throw new Error(response.data?.message || 'Failed to fetch data');
        }
      } catch (error) {
        // Check if it's an access control error
        if (error.response && [401, 403].includes(error.response.status)) {
          AccessUtils.showCompliancePerformanceAnalyticsDenied();
          return;
        }
        
        console.error('Error fetching maturity data:', error);
        this.error = error.response?.data?.message || error.message || 'Failed to load data';
      } finally {
        this.loading = false;
      }
    },
    
    updateChartData() {
      if (!this.maturityData) return;
      
      const totals = this.maturityData.summary.total_by_maturity;
      
      this.chartData = {
        labels: this.maturityLevels,
        datasets: [{
          data: this.maturityLevels.map(level => totals[level] || 0),
          backgroundColor: [
            '#f43f5e', // Initial
            '#3b82f6', // Developing
            '#f59e0b', // Defined
            '#10b981', // Managed
            '#8b5cf6'  // Optimizing
          ],
          borderRadius: 4,
          maxBarThickness: 32,
          borderSkipped: false
        }]
      };
    },
    
    getMaturityCount(level) {
      if (!this.maturityData) return 0;
      return this.maturityData.summary.total_by_maturity[level] || 0;
    },

    getTotalCompliances() {
      if (!this.maturityData) return 0;
      return this.maturityData.summary.total_compliances || 0;
    },

    async fetchNonComplianceCount() {
      this.nonComplianceLoading = true;
      this.nonComplianceError = null;
      try {
        const response = await complianceService.getNonComplianceCount();
        console.log('Non-Compliance Response:', response);
        if (response.data && response.data.success) {
          this.nonComplianceData = response.data.data;
          this.updateNonComplianceChartData();
        } else {
          throw new Error(response.data?.message || 'Failed to fetch non-compliance count');
        }
      } catch (error) {
        // Check if it's an access control error
        if (error.response && [401, 403].includes(error.response.status)) {
          AccessUtils.showCompliancePerformanceAnalyticsDenied();
          return;
        }
        
        console.error('Error fetching non-compliance count:', error);
        this.nonComplianceError = error.response?.data?.message || error.message || 'Failed to load non-compliance data';
      } finally {
        this.nonComplianceLoading = false;
      }
    },

    updateNonComplianceChartData() {
      if (!this.nonComplianceData || !this.nonComplianceData.framework_breakdown) return;
      
      const breakdown = this.nonComplianceData.framework_breakdown;
      
      // Add null check for breakdown array
      if (!Array.isArray(breakdown) || breakdown.length === 0) return;
      
      // Modern gradient colors for doughnut chart
      const colors = [
        '#ef4444',  // Red
        '#f97316',  // Orange
        '#eab308',  // Yellow
        '#84cc16',  // Lime
        '#22c55e',  // Green
        '#14b8a6',  // Teal
        '#06b6d4',  // Cyan
        '#3b82f6',  // Blue
        '#8b5cf6',  // Violet
        '#ec4899'   // Pink
      ];
      
      this.nonComplianceChartData = {
        labels: breakdown.map(item => item?.framework_name || 'Unknown'),
        datasets: [{
          data: breakdown.map(item => item?.count || 0),
          backgroundColor: colors.slice(0, breakdown.length),
          borderWidth: 2,
          borderColor: '#ffffff',
          hoverBorderWidth: 3,
          hoverBorderColor: '#f8fafc'
        }]
      };
    },



    async fetchAutomatedCount() {
      this.automatedLoading = true;
      this.automatedError = null;
      try {
        const response = await complianceService.getAutomatedControlsCount();
        console.log('Automated Controls Response:', response);
        if (response.data && response.data.success) {
          this.automatedData = response.data.data;
          this.updateAutomatedChartData();
        } else {
          throw new Error(response.data?.message || 'Failed to fetch automated controls data');
        }
      } catch (error) {
        // Check if it's an access control error
        if (error.response && [401, 403].includes(error.response.status)) {
          AccessUtils.showCompliancePerformanceAnalyticsDenied();
          return;
        }
        
        console.error('Error fetching automated controls data:', error);
        this.automatedError = error.response?.data?.message || error.message || 'Failed to load automated controls data';
      } finally {
        this.automatedLoading = false;
      }
    },

    updateAutomatedChartData() {
      if (!this.automatedData) return;
      
      // Add null checks and default values to prevent null reference errors
      const automatedPercentage = this.automatedData.automated_percentage || 0;
      const manualPercentage = this.automatedData.manual_percentage || 0;
      
      this.automatedChartData = {
        labels: ['Automated', 'Manual'],
        datasets: [{
          data: [automatedPercentage, manualPercentage],
          backgroundColor: [
            '#3b82f6',  // Blue for automated
            '#94a3b8'   // Gray for manual
          ],
          borderWidth: 0
        }]
      };
    },

    async fetchRepetitionsData() {
      this.repetitionsLoading = true;
      this.repetitionsError = null;
      try {
        const response = await complianceService.getNonComplianceRepetitions();
        console.log('Repetitions Response:', response);
        if (response.data && response.data.success) {
          this.repetitionsData = response.data.data;
          this.updateRepetitionsChartData();
        } else {
          throw new Error(response.data?.message || 'Failed to fetch repetitions data');
        }
      } catch (error) {
        // Check if it's an access control error
        if (error.response && [401, 403].includes(error.response.status)) {
          AccessUtils.showCompliancePerformanceAnalyticsDenied();
          return;
        }
        
        console.error('Error fetching repetitions data:', error);
        this.repetitionsError = error.response?.data?.message || error.message || 'Failed to load repetitions data';
      } finally {
        this.repetitionsLoading = false;
      }
    },

    updateRepetitionsChartData() {
      if (!this.repetitionsData || !this.repetitionsData.distribution) return;
      
      const distribution = this.repetitionsData.distribution;
      
      // Add null check for distribution array
      if (!Array.isArray(distribution) || distribution.length === 0) return;
      
      this.repetitionsChartData = {
        labels: distribution.map(item => item?.repetitions || 0),
        datasets: [{
          data: distribution.map(item => item?.occurrences || 0),
          backgroundColor: '#dc2626',  // Red color
          borderRadius: 4,
          maxBarThickness: 32
        }]
      };
    },

    async fetchOntimeMitigationData() {
      this.ontimeMitigationLoading = true;
      this.ontimeMitigationError = null;
      try {
        const response = await complianceService.getOntimeMitigationPercentage();
        console.log('On-time Mitigation Response:', response);
        if (response.data && response.data.success) {
          // Ensure we have all required data with defaults
          this.ontimeMitigationData = {
            on_time_percentage: response.data.data.on_time_percentage || 0,
            total_completed: response.data.data.total_completed || 0,
            completed_on_time: response.data.data.completed_on_time || 0,
            completed_late: response.data.data.completed_late || 0
          };
        } else {
          throw new Error(response.data?.message || 'Failed to fetch on-time mitigation data');
        }
      } catch (error) {
        // Check if it's an access control error
        if (error.response && [401, 403].includes(error.response.status)) {
          AccessUtils.showCompliancePerformanceAnalyticsDenied();
          return;
        }
        
        console.error('Error fetching on-time mitigation data:', error);
        this.ontimeMitigationError = error.response?.data?.message || error.message || 'Failed to load on-time mitigation data';
      } finally {
        this.ontimeMitigationLoading = false;
      }
    },

    async fetchStatusOverview() {
      this.statusOverviewLoading = true;
      this.statusOverviewError = null;
      try {
        const response = await complianceService.getComplianceStatusOverview();
        if (response.data && response.data.success) {
          this.statusOverviewData = response.data.data;
          this.updateStatusOverviewChart();
        } else {
          throw new Error(response.data?.message || 'Failed to fetch status overview data');
        }
      } catch (error) {
        // Check if it's an access control error
        if (error.response && [401, 403].includes(error.response.status)) {
          AccessUtils.showCompliancePerformanceAnalyticsDenied();
          return;
        }
        
        console.error('Error fetching status overview:', error);
        this.statusOverviewError = error.response?.data?.message || error.message || 'Failed to load status overview';
      } finally {
        this.statusOverviewLoading = false;
      }
    },

    updateStatusOverviewChart() {
      if (!this.statusOverviewData) return;

      // Define colors for each status
      const statusColors = {
        'Approved': '#10B981',
        'Under Review': '#3B82F6',
        'Active': '#F59E0B',
        'Rejected': '#EF4444'
      };

      const hoverColors = {
        'Approved': '#059669',
        'Under Review': '#2563EB',
        'Active': '#D97706',
        'Rejected': '#DC2626'
      };

      const labels = Object.keys(this.statusOverviewData.percentages);
      
      this.statusOverviewChartData = {
        labels,
        datasets: [{
          data: Object.values(this.statusOverviewData.percentages),
          backgroundColor: labels.map(status => statusColors[status]),
          hoverBackgroundColor: labels.map(status => hoverColors[status]),
          borderWidth: 0,
          borderRadius: 4
        }]
      };
    },

    async fetchReputationalData() {
      this.reputationalLoading = true;
      this.reputationalError = null;
      try {
        const response = await complianceService.getReputationalImpact();
        console.log('Reputational Impact Response:', response);
        if (response.data && response.data.success) {
          this.reputationalData = response.data.data;
          this.updateReputationalChart();
        } else {
          throw new Error(response.data?.message || 'Failed to fetch reputational impact data');
        }
      } catch (error) {
        console.error('Error fetching reputational impact:', error);
        this.reputationalError = error.response?.data?.message || error.message || 'Failed to load reputational impact data';
        
        // Set default empty data structure to prevent chart errors
        this.reputationalData = {
          impact_counts: { low: 0, medium: 0, high: 0 },
          impact_percentages: { low: 0, medium: 0, high: 0 },
          timeline_data: {
            dates: [],
            low: [],
            medium: [],
            high: []
          },
          total_risks: 0
        };
      } finally {
        this.reputationalLoading = false;
      }
    },

    updateReputationalChart() {
      if (!this.reputationalData?.impact_counts) {
        // Set default empty chart data
        this.reputationalChartData = {
          labels: ['Low', 'Medium', 'High'],
          datasets: [{
            label: 'Impact Count',
            data: [0, 0, 0],
            borderColor: '#3b82f6',
            backgroundColor: 'rgba(59, 130, 246, 0.1)',
            tension: 0.4,
            fill: true,
            pointBackgroundColor: '#3b82f6',
            pointBorderColor: '#fff',
            pointRadius: 5,
            pointHoverRadius: 7
          }]
        };
        return;
      }

      // Get impact counts directly
      const { low, medium, high } = this.reputationalData.impact_counts;

      // Create line chart data
      this.reputationalChartData = {
        labels: ['Low', 'Medium', 'High'],
        datasets: [{
          label: 'Impact Count',
          data: [low, medium, high],
          borderColor: '#3b82f6',
          backgroundColor: 'rgba(59, 130, 246, 0.1)',
          tension: 0.4,
          fill: true,
          pointBackgroundColor: ['#10b981', '#f59e0b', '#ef4444'],
          pointBorderColor: '#fff',
          pointRadius: 6,
          pointHoverRadius: 8
        }]
      };
    },

    async fetchRemediationCost() {
      this.remediationCostLoading = true;
      this.remediationCostError = null;
      try {
        const response = await complianceService.getRemediationCost();
        console.log('Remediation Cost Response:', response);
        if (response.data && response.data.success) {
          this.remediationCostData = response.data.data;
          this.updateRemediationCostChart();
        } else {
          throw new Error(response.data?.message || 'Failed to fetch remediation cost data');
        }
      } catch (error) {
        console.error('Error fetching remediation cost:', error);
        this.remediationCostError = error.response?.data?.message || error.message || 'Failed to load remediation cost data';
      } finally {
        this.remediationCostLoading = false;
      }
    },

    updateRemediationCostChart() {
      if (!this.remediationCostData || !this.remediationCostData.time_series_chart) return;
      
      const timeData = this.remediationCostData.time_series_chart;
      
      this.remediationCostChartData = {
        labels: timeData.labels,
        datasets: [{
          label: 'Remediation Cost',
          data: timeData.values,
          borderColor: '#ef4444',
          backgroundColor: 'rgba(239, 68, 68, 0.1)',
          borderWidth: 2,
          fill: true,
          tension: 0.4,
          pointBackgroundColor: '#ef4444',
          pointBorderColor: '#fff',
          pointBorderWidth: 2,
          pointRadius: 4,
          pointHoverRadius: 6
        }]
      };
    },

    async fetchNonCompliantIncidents() {
      this.nonCompliantIncidentsLoading = true;
      this.nonCompliantIncidentsError = null;
      try {
        const response = await complianceService.getNonCompliantIncidents(this.selectedPeriod);
        console.log('Non-Compliant Incidents Response:', response);
        if (response.data && response.data.success) {
          this.nonCompliantIncidentsData = response.data.data;
          this.updateNonCompliantIncidentsChart();
        } else {
          throw new Error(response.data?.message || 'Failed to fetch non-compliant incidents data');
        }
      } catch (error) {
        console.error('Error fetching non-compliant incidents:', error);
        this.nonCompliantIncidentsError = error.response?.data?.message || error.message || 'Failed to load non-compliant incidents data';
      } finally {
        this.nonCompliantIncidentsLoading = false;
      }
    },
    
    updateNonCompliantIncidentsChart() {
      if (!this.nonCompliantIncidentsData || !this.nonCompliantIncidentsData.trend_data) return;
      
      const trendData = this.nonCompliantIncidentsData.trend_data;
      
      this.nonCompliantIncidentsChartData = {
        labels: trendData.labels,
        datasets: [{
          label: 'Non-Compliant Incidents',
          data: trendData.values,
          backgroundColor: '#dc2626',
          borderRadius: 4,
          maxBarThickness: 32,
          borderSkipped: false
        }]
      };
    },
    
    getCriticalityClass(criticality) {
      if (!criticality) return '';
      
      const lowerCriticality = criticality.toLowerCase();
      if (lowerCriticality === 'high') return 'high-criticality';
      if (lowerCriticality === 'medium') return 'medium-criticality';
      if (lowerCriticality === 'low') return 'low-criticality';
      
      return '';
    },
    
    truncateText(text, maxLength) {
      if (!text) return '';
      return text.length > maxLength ? text.substring(0, maxLength) + '...' : text;
    },
    
    formatNumber(value) {
      return value.toLocaleString('en-US');
    },
    // Initialize KPI loading in prioritized batches
    async initKpi() {
      // Load the most visible/critical cards first in parallel
      const criticalPromises = [
        this.fetchMaturityData(),
        this.fetchNonComplianceCount(),
        this.fetchAutomatedCount(),
        this.fetchStatusOverview()
      ]
      await Promise.allSettled(criticalPromises)

      // Then load the secondary cards without blocking UI
      const secondaryPromises = [
        this.fetchRepetitionsData(),
        this.fetchOntimeMitigationData(),
        this.fetchReputationalData(),
        this.fetchRemediationCost(),
        this.fetchNonCompliantIncidents()
      ]
      Promise.allSettled(secondaryPromises)
    },
    
    setupSidebarListener() {
      // Create a mutation observer to watch for sidebar class changes
      this.sidebarObserver = new MutationObserver((mutations) => {
        mutations.forEach((mutation) => {
          if (mutation.type === 'attributes' && mutation.attributeName === 'class') {
            this.adjustLayoutForSidebar()
          }
        })
      })
      
      // Start observing the sidebar
      const sidebar = document.querySelector('.sidebar')
      if (sidebar) {
        this.sidebarObserver.observe(sidebar, {
          attributes: true,
          attributeFilter: ['class']
        })
        
        // Initial adjustment
        this.adjustLayoutForSidebar()
      }
    },
    
    adjustLayoutForSidebar() {
      const sidebar = document.querySelector('.sidebar')
      const dashboard = document.querySelector('.kpi-dashboard')
      
      if (sidebar && dashboard && !this.isFullscreen) {
        const isCollapsed = sidebar.classList.contains('collapsed')
        
        if (isCollapsed) {
          // Sidebar is collapsed (60px width)
          dashboard.style.paddingLeft = '80px'
          dashboard.style.width = 'calc(100vw - 60px)'
          dashboard.style.maxWidth = 'calc(100vw - 60px)'
        } else {
          // Sidebar is expanded (280px width)
          dashboard.style.paddingLeft = '300px'
          dashboard.style.width = 'calc(100vw - 280px)'
          dashboard.style.maxWidth = 'calc(100vw - 280px)'
        }
      }
    },

    toggleFullscreen() {
      this.isFullscreen = !this.isFullscreen
      
      if (this.isFullscreen) {
        // Enter fullscreen mode
        this.enterFullscreen()
      } else {
        // Exit fullscreen mode
        this.exitFullscreen()
      }
    },

    enterFullscreen() {
      const dashboard = document.querySelector('.kpi-dashboard')
      if (dashboard) {
        dashboard.style.position = 'fixed'
        dashboard.style.top = '0'
        dashboard.style.left = '0'
        dashboard.style.width = '100vw'
        dashboard.style.height = '100vh'
        dashboard.style.maxWidth = '100vw'
        dashboard.style.maxHeight = '100vh'
        dashboard.style.padding = '20px'
        dashboard.style.paddingLeft = '20px'
        dashboard.style.zIndex = '9999'
        dashboard.style.backgroundColor = '#f8fafc'
        dashboard.style.overflow = 'auto'
        
        // Hide sidebar and header if they exist
        const sidebar = document.querySelector('.sidebar')
        const header = document.querySelector('.header, .navbar, .top-bar')
        if (sidebar) sidebar.style.display = 'none'
        if (header) header.style.display = 'none'
        
        // Add escape key listener
        document.addEventListener('keydown', this.handleEscapeKey)
      }
    },

    exitFullscreen() {
      const dashboard = document.querySelector('.kpi-dashboard')
      if (dashboard) {
        dashboard.style.position = ''
        dashboard.style.top = ''
        dashboard.style.left = ''
        dashboard.style.width = ''
        dashboard.style.height = ''
        dashboard.style.maxWidth = ''
        dashboard.style.maxHeight = ''
        dashboard.style.padding = ''
        dashboard.style.paddingLeft = ''
        dashboard.style.zIndex = ''
        dashboard.style.backgroundColor = ''
        dashboard.style.overflow = ''
        
        // Show sidebar and header if they exist
        const sidebar = document.querySelector('.sidebar')
        const header = document.querySelector('.header, .navbar, .top-bar')
        if (sidebar) sidebar.style.display = ''
        if (header) header.style.display = ''
        
        // Remove escape key listener
        document.removeEventListener('keydown', this.handleEscapeKey)
        
        // Re-adjust layout for sidebar
        this.$nextTick(() => {
          this.adjustLayoutForSidebar()
        })
      }
    },

    handleEscapeKey(event) {
      if (event.key === 'Escape' && this.isFullscreen) {
        this.toggleFullscreen()
      }
    }
  },
  mounted() {
    // Immediately show skeletonless cards and load data in the background
    this.initKpi()
    
    // Listen for sidebar state changes
    this.setupSidebarListener()
  },
  
  beforeUnmount() {
    // Clean up sidebar listener
    if (this.sidebarObserver) {
      this.sidebarObserver.disconnect()
    }
    
    // Clean up fullscreen event listener
    document.removeEventListener('keydown', this.handleEscapeKey)
    
    // Exit fullscreen if still active
    if (this.isFullscreen) {
      this.exitFullscreen()
    }
  }
}
</script>

<style scoped>
/* Main Dashboard Container */
.kpi-dashboard {
  padding: 20px;
  padding-left: 300px; /* Account for sidebar width (280px) + additional spacing */
  background: #f8fafc;
  min-height: 100vh;
  margin-left: 0;
  box-sizing: border-box;
  width: calc(100vw - 280px); /* Ensure content doesn't exceed viewport minus sidebar */
  max-width: calc(100vw - 280px);
  transition: all 0.3s ease;
}

/* Fullscreen Controls */
.fullscreen-controls {
  position: fixed;
  top: 20px;
  right: 20px;
  z-index: 10000;
  display: flex;
  gap: 10px;
}

.fullscreen-toggle {
  background: rgba(255, 255, 255, 0.9);
  border: 1px solid #e2e8f0;
  border-radius: 8px;
  padding: 8px 16px;
  font-size: 14px;
  font-weight: 500;
  color: #475569;
  cursor: pointer;
  transition: all 0.2s ease;
  backdrop-filter: blur(10px);
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  display: flex;
  align-items: center;
  gap: 6px;
}

.fullscreen-toggle:hover {
  background: rgba(255, 255, 255, 1);
  border-color: #3b82f6;
  color: #3b82f6;
  transform: translateY(-1px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}

.fullscreen-toggle:active {
  transform: translateY(0);
}

/* Fullscreen Mode Styles */
.kpi-dashboard.fullscreen {
  position: fixed !important;
  top: 0 !important;
  left: 0 !important;
  width: 100vw !important;
  height: 100vh !important;
  max-width: 100vw !important;
  max-height: 100vh !important;
  padding: 20px !important;
  padding-left: 20px !important;
  z-index: 9999 !important;
  background-color: #f8fafc !important;
  overflow: auto !important;
  margin: 0 !important;
}

/* Fullscreen specific adjustments */
.kpi-dashboard.fullscreen .charts-section {
  grid-template-columns: repeat(3, 1fr);
  gap: 24px;
}

.kpi-dashboard.fullscreen .kpi-card {
  min-height: 320px;
}

.kpi-dashboard.fullscreen .incidents-row .non-compliant-incidents-card {
  min-height: 520px;
}

/* Hide fullscreen controls when not in fullscreen */
.kpi-dashboard:not(.fullscreen) .fullscreen-controls {
  display: none;
}

/* Multi-Section Layout */
.kpi-sections {
  display: flex;
  flex-direction: column;
  gap: 24px;
  max-width: 1400px;
  margin: 0 auto;
  width: 100%;
}

/* Main Grid Layout */
.charts-section, .numbers-section {
  display: grid;
  gap: 20px;
  width: 100%;
}

.charts-section {
  grid-template-columns: repeat(3, 1fr);
}

.numbers-section {
  grid-template-columns: 1fr;
}

/* Incidents Row Layout */
.incidents-row {
  margin-top: 12px;
  margin-bottom: 12px;
}

.incidents-row .non-compliant-incidents-card {
  min-height: 480px;
}

/* Charts Section - Left Side */
.charts-section {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 20px;
  align-content: start;
  width: 100%;
  margin-left: 0; /* Ensure no left margin */
  padding-left: 0; /* Ensure no left padding */
}

/* Ensure individual KPI cards have proper spacing */
.kpi-card {
  background: #ffffff;
  border-radius: 12px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
  border: 1px solid #e2e8f0;
  padding: 20px;
  transition: all 0.3s ease;
  position: relative;
  overflow: hidden;
  margin: 0; /* Remove any default margins */
  min-width: 0; /* Allow cards to shrink properly */
}

/* Ensure chart containers don't overflow */
.kpi-chart {
  width: 100%;
  max-width: 100%;
  overflow: hidden;
}

/* Ensure the first card (maturity chart) has proper left spacing */
.charts-section .kpi-card:first-child {
  margin-left: 0;
  padding-left: 20px;
}

/* Ensure proper spacing between cards */
.charts-section .kpi-card + .kpi-card {
  margin-left: 0;
}

/* Responsive adjustments for different screen sizes */
@media (max-width: 1600px) {
  .kpi-dashboard:not(.fullscreen) {
    padding-left: 280px;
    width: calc(100vw - 280px);
    max-width: calc(100vw - 280px);
  }
  
  .charts-section {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 1200px) {
  .kpi-dashboard:not(.fullscreen) {
    padding-left: 260px;
    width: calc(100vw - 260px);
    max-width: calc(100vw - 260px);
  }
  
  .charts-section {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 768px) {
  .kpi-dashboard:not(.fullscreen) {
    padding: 16px;
    padding-left: 16px;
    width: 100vw;
    max-width: 100vw;
    margin-left: 0;
  }
  
  .charts-section {
    grid-template-columns: 1fr;
    gap: 16px;
  }
  
  .kpi-card {
    min-height: 300px;
    padding: 16px;
  }
  
  .fullscreen-controls {
    top: 10px;
    right: 10px;
  }
  
  .fullscreen-toggle {
    padding: 6px 12px;
    font-size: 12px;
  }
}

/* Handle sidebar collapsed state */
@media (max-width: 1024px) {
  .kpi-dashboard:not(.fullscreen) {
    padding-left: 80px; /* Account for collapsed sidebar (60px) + spacing */
    width: calc(100vw - 60px);
    max-width: calc(100vw - 60px);
  }
}

/* Ensure proper spacing when sidebar is very narrow */
@media (max-width: 600px) {
  .kpi-dashboard:not(.fullscreen) {
    padding-left: 20px;
    width: calc(100vw - 20px);
    max-width: calc(100vw - 20px);
  }
  
  .charts-section {
    gap: 12px;
  }
  
  .kpi-card {
    padding: 16px;
  }
}

/* Ensure content doesn't get cut off on the right side */
.kpi-dashboard {
  overflow-x: hidden;
  overflow-y: auto;
}

/* Ensure charts section has proper right margin */
.kpi-sections {
  padding-right: 20px;
  box-sizing: border-box;
}

/* Ensure individual cards don't overflow */
.kpi-card {
  box-sizing: border-box;
  max-width: 100%;
  overflow: hidden;
}

/* Ensure chart containers are properly sized */
.kpi-chart {
  box-sizing: border-box;
  max-width: 100%;
  overflow: hidden;
}

/* Ensure the grid layout respects container boundaries */
.charts-section {
  box-sizing: border-box;
  max-width: 100%;
  overflow: hidden;
}

/* Ensure proper spacing for maturity grid */
.maturity-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 8px;
  padding: 8px 4px;
  margin-top: auto;
  box-sizing: border-box;
  max-width: 100%;
}

.maturity-item {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 6px 8px;
  background: #f8fafc;
  border-radius: 6px;
  font-size: 0.85rem;
  box-sizing: border-box;
  max-width: 100%;
  overflow: hidden;
}

.maturity-color {
  width: 10px;
  height: 10px;
  border-radius: 3px;
  flex-shrink: 0;
}

/* Modern color palette for maturity levels */
.initial { background-color: #f43f5e; }
.developing { background-color: #3b82f6; }
.defined { background-color: #f59e0b; }
.managed { background-color: #10b981; }
.optimizing { background-color: #8b5cf6; }

.maturity-label {
  color: #475569;
  flex: 1;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  font-size: 0.85rem;
  max-width: 100%;
}

.maturity-count {
  font-weight: 600;
  color: #1e293b;
  margin-left: 8px;
}

/* Ensure total count text has proper spacing */
.total-count {
  margin-top: 16px;
  padding: 12px 0;
  text-align: center;
  font-weight: 600;
  color: #1e293b;
  background: #f8fafc;
  border-radius: 8px;
  border: 1px solid #e2e8f0;
}

/* Ensure on-time mitigation card has proper spacing */
.ontime-mitigation-card {
  display: flex;
  flex-direction: column;
  box-sizing: border-box;
  max-width: 100%;
  overflow: hidden;
}

.ontime-mitigation-content {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 24px;
  padding: 16px 0;
  box-sizing: border-box;
  max-width: 100%;
}

.ontime-percentage-circle {
  width: 140px;
  height: 140px;
  border-radius: 50%;
  background: linear-gradient(135deg, #3b82f6 0%, #2563eb 100%);
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  color: white;
  box-shadow: 0 4px 12px rgba(59, 130, 246, 0.2);
  transition: all 0.3s ease;
  margin: 0 auto;
  flex-shrink: 0;
}

.ontime-percentage-circle.high-rate {
  background: linear-gradient(135deg, #10b981, #059669);
}

.percentage-value {
  font-size: 24px;
  font-weight: 700;
  line-height: 1;
}

.percentage-label {
  font-size: 12px;
  font-weight: 500;
  opacity: 0.9;
}

.ontime-stats {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 12px;
  width: 100%;
  max-width: 100%;
  box-sizing: border-box;
}

.ontime-stat-item {
  text-align: center;
  padding: 12px 8px;
  background: #f8fafc;
  border-radius: 8px;
  border: 1px solid #e2e8f0;
  box-sizing: border-box;
  max-width: 100%;
  overflow: hidden;
}

.stat-value {
  font-size: 18px;
  font-weight: 700;
  color: #1e293b;
  margin-bottom: 4px;
}

.stat-label {
  font-size: 12px;
  color: #64748b;
  font-weight: 500;
}

/* Repetitions Statistics */
.repetitions-stats {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 12px;
  margin-top: 16px;
  padding-top: 16px;
  border-top: 1px solid #e2e8f0;
}

.repetition-stat-item {
  text-align: center;
  padding: 12px;
  border-radius: 8px;
  background: #fef2f2;
  border: 1px solid #fecaca;
}

.repetition-stat-value {
  font-size: 24px;
  font-weight: 700;
  color: #dc2626;
  margin-bottom: 4px;
}

.repetition-stat-label {
  font-size: 12px;
  color: #7f1d1d;
  font-weight: 500;
}

/* Controls Statistics */
.automated-stats {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 16px;
  margin-top: 16px;
  padding-top: 16px;
  border-top: 1px solid #e2e8f0;
}

.stat-item {
  text-align: center;
  padding: 16px;
  border-radius: 8px;
  background: #f8fafc;
}

.automated-stat {
  color: #3b82f6;
}

.manual-stat {
  color: #94a3b8;
}

/* Status Statistics */
.status-stats {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 12px;
  margin-top: 16px;
  padding-top: 16px;
  border-top: 1px solid #e2e8f0;
}

.status-stat-item {
  text-align: center;
  padding: 12px;
  border-radius: 8px;
  background: #f8fafc;
  border: 1px solid #e2e8f0;
}

.status-stat-item.approved {
  background: #f0fdf4;
  border-color: #bbf7d0;
}

.status-stat-item.under-review {
  background: #eff6ff;
  border-color: #bfdbfe;
}

.status-stat-item.active {
  background: #fffbeb;
  border-color: #fed7aa;
}

.status-stat-item.rejected {
  background: #fef2f2;
  border-color: #fecaca;
}

.status-stat-value {
  font-size: 20px;
  font-weight: 700;
  color: #1e293b;
  margin-bottom: 4px;
}

.status-stat-label {
  font-size: 12px;
  color: #64748b;
  font-weight: 500;
  margin-bottom: 2px;
}

.status-stat-percentage {
  font-size: 11px;
  color: #94a3b8;
  font-weight: 500;
}

/* Non-Compliance Summary */
.non-compliance-summary {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 16px;
  margin-top: 16px;
  padding-top: 16px;
  border-top: 1px solid #e2e8f0;
}

.total-count,
.framework-count {
  text-align: center;
  padding: 16px;
  border-radius: 8px;
  background: #fef2f2;
  border: 1px solid #fecaca;
}

.count-value {
  font-size: 28px;
  font-weight: 700;
  color: #dc2626;
  margin-bottom: 4px;
}

.count-label {
  font-size: 12px;
  color: #7f1d1d;
  font-weight: 500;
}

/* Non-Compliant Incidents Split Layout */
.non-compliant-incidents-content {
  display: flex;
  gap: 24px;
  height: calc(100% - 60px);
}

.incidents-chart-section,
.incidents-table-section {
  flex: 1;
  display: flex;
  flex-direction: column;
}

.incidents-chart-section {
  border-right: 1px solid #e2e8f0;
  padding-right: 20px;
}

.incidents-table-section {
  padding-left: 4px;
  overflow-y: auto;
}

/* Incidents Summary */
.incidents-summary {
  display: flex;
  flex-direction: column;
  gap: 16px;
  margin-top: 16px;
  padding-top: 16px;
  border-top: 1px solid #e2e8f0;
  margin-bottom: 16px;
}

.incidents-count {
  text-align: center;
  padding: 16px;
  border-radius: 8px;
  background: #fef2f2;
  border: 1px solid #fecaca;
}

.count-period {
  font-size: 12px;
  color: #7f1d1d;
  margin-top: 4px;
}

.count-change {
  font-size: 14px;
  font-weight: 600;
  margin-top: 8px;
}

.count-change.positive {
  color: #dc2626;
}

.count-change.negative {
  color: #10b981;
}

.change-label {
  font-size: 11px;
  font-weight: 400;
  opacity: 0.8;
}

.unique-incidents {
  text-align: center;
  padding: 12px;
  border-radius: 6px;
  background: #f8fafc;
}

.unique-value {
  font-size: 20px;
  font-weight: 700;
  color: #1e293b;
  margin-bottom: 4px;
}

.unique-label {
  font-size: 12px;
  color: #64748b;
  font-weight: 500;
}

/* Top Incidents */
.top-incidents {
  margin-top: 16px;
  padding-top: 16px;
  border-top: 1px solid #e2e8f0;
}

.top-incidents-header {
  font-size: 14px;
  font-weight: 600;
  color: #1e293b;
  margin-bottom: 12px;
}

.top-incident-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 8px;
  border-radius: 6px;
  margin-bottom: 8px;
  background: #f8fafc;
}

.top-incident-item.high-criticality {
  background: #fef2f2;
  border-left: 4px solid #dc2626;
}

.top-incident-item.medium-criticality {
  background: #fffbeb;
  border-left: 4px solid #f59e0b;
}

.top-incident-item.low-criticality {
  background: #f0fdf4;
  border-left: 4px solid #10b981;
}

.incident-rank {
  font-size: 14px;
  font-weight: 700;
  color: #64748b;
  min-width: 20px;
}

.incident-details {
  flex: 1;
}

.incident-description {
  font-size: 12px;
  color: #1e293b;
  font-weight: 500;
  margin-bottom: 4px;
}

.incident-meta {
  display: flex;
  gap: 12px;
  font-size: 11px;
}

.incident-criticality {
  font-weight: 600;
  text-transform: uppercase;
}

.incident-count {
  color: #64748b;
}

/* Cost Summary */
.cost-summary {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 16px;
  margin-top: 16px;
  padding-top: 16px;
  border-top: 1px solid #e2e8f0;
  margin-bottom: 16px;
}

.total-cost,
.avg-cost {
  text-align: center;
  padding: 16px;
  border-radius: 8px;
  background: #f0f9ff;
  border: 1px solid #bae6fd;
}

.cost-value {
  font-size: 24px;
  font-weight: 700;
  color: #0c4a6e;
  margin-bottom: 4px;
}

.cost-label {
  font-size: 12px;
  color: #0369a1;
  font-weight: 500;
}

.cost-categories {
  padding-top: 16px;
  border-top: 1px solid #e2e8f0;
}

.category-label {
  font-size: 14px;
  font-weight: 600;
  color: #1e293b;
  margin-bottom: 12px;
}

.category-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 8px 12px;
  border-radius: 6px;
  background: #f8fafc;
  margin-bottom: 6px;
}

.category-name {
  font-size: 12px;
  color: #475569;
  font-weight: 500;
}

.category-cost {
  font-size: 12px;
  color: #1e293b;
  font-weight: 600;
}

/* Error Message Styles */
.error-message {
  text-align: center;
  padding: 20px;
  background: #fef2f2;
  border: 1px solid #fecaca;
  border-radius: 8px;
  color: #dc2626;
  font-size: 14px;
}

.error-message button {
  margin-top: 12px;
  padding: 8px 16px;
  background: #dc2626;
  color: white;
  border: none;
  border-radius: 6px;
  cursor: pointer;
  font-size: 12px;
  font-weight: 500;
}

.error-message button:hover {
  background: #b91c1c;
}

/* Responsive Design */
@media (max-width: 1200px) {
  .charts-section {
    grid-template-columns: repeat(2, 1fr);
  }
  
.maturity-card {
  grid-column: span 2;
}

.ontime-mitigation-card {
    grid-column: span 1;
}

.repetitions-card {
  grid-column: span 2;
  }
  
  .non-compliant-incidents-content {
    flex-direction: column;
  }
  
  .incidents-chart-section {
    border-right: none;
    border-bottom: 1px solid #e2e8f0;
    padding-right: 0;
    padding-bottom: 20px;
    margin-bottom: 20px;
  }
  
  .incidents-table-section {
    padding-left: 0;
  }
}

@media (max-width: 480px) {
  .kpi-dashboard {
    padding: 12px;
  }
  
  .maturity-grid {
    grid-template-columns: repeat(2, 1fr);
  }
  
  .ontime-stats,
  .repetitions-stats,
  .automated-stats,
  .status-stats {
    grid-template-columns: 1fr;
  }
}

/* Loading and Animation States */
.kpi-card.loading {
  opacity: 0.7;
  pointer-events: none;
}

.kpi-card.loading::after {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: linear-gradient(90deg, transparent, rgba(255,255,255,0.4), transparent);
  animation: loading 1.5s infinite;
}

@keyframes loading {
  0% { transform: translateX(-100%); }
  100% { transform: translateX(100%); }
}

/* Chart-specific adjustments */
canvas {
  max-height: 100% !important;
}

/* Ensure proper chart responsiveness */
.kpi-chart canvas,
.repetitions-chart-container canvas,
.automated-chart-container canvas,
.status-chart-container canvas,
.non-compliance-chart-container canvas,
.incidents-chart-container canvas,
.remediation-chart-container canvas {
  max-width: 100% !important;
  height: auto !important;
}
</style>
