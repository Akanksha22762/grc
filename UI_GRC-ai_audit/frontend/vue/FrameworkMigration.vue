<template>
  <div class="FM_framework-migration-container">
    <!-- Header -->
    <div class="FM_framework-migration-header">
      <h1 class="FM_framework-migration-title">Migration Gap Analysis</h1>
      <p class="FM_framework-migration-subtitle">
        Streamline your compliance migration process with comprehensive gap analysis and step-by-step migration tools
      </p>
    </div>

    <!-- Action Cards -->
    <div class="FM_action-cards-grid">
      <div class="FM_action-card" @click="navigateTo('/framework-migration/comparison')">
        <div class="FM_action-card-icon">
          <i class="fas fa-exchange-alt"></i>
        </div>
        <div class="FM_action-card-content">
          <h3 class="FM_action-card-title">Compare Frameworks</h3>
          <p class="FM_action-card-description">
            Side-by-side framework comparison with detailed change analysis and visual indicators
          </p>
          <button class="FM_action-card-button">
            Compare Frameworks
          </button>
        </div>
      </div>

      <div class="FM_action-card" @click="navigateTo('/framework-migration/migration')">
        <div class="FM_action-card-icon">
          <i class="fas fa-route"></i>
        </div>
        <div class="FM_action-card-content">
          <h3 class="FM_action-card-title">Start Migration</h3>
          <p class="FM_action-card-description">
            Step-by-step migration process with gap analysis and action planning
          </p>
          <button class="FM_action-card-button">
            Start Migration Process
          </button>
        </div>
      </div>

      <div class="FM_action-card">
        <div class="FM_action-card-icon">
          <i class="fas fa-chart-bar"></i>
        </div>
        <div class="FM_action-card-content">
          <h3 class="FM_action-card-title">View Reports</h3>
          <p class="FM_action-card-description">
            Analytics and insights into your compliance journey and migration progress
          </p>
          <button class="FM_action-card-button FM_action-card-button-outline">
            View Reports
          </button>
        </div>
      </div>
    </div>

    <!-- Migration Overview -->
    <div class="FM_migration-overview-card">
      <div class="FM_migration-overview-header">
        <h3 class="FM_migration-overview-title">
          <span class="FM_migration-status-badge">IN PROGRESS</span>
          ISO 27001:2013 → 2022 Migration Progress
        </h3>
      </div>
      <div class="FM_migration-overview-content">
        <div class="FM_progress-section">
          <div class="FM_progress-info">
            <span class="FM_progress-label">Migration Progress</span>
            <span class="FM_progress-percentage">80% Complete</span>
          </div>
          <div class="FM_progress-bar">
            <div class="FM_progress-fill" style="width: 80%"></div>
          </div>
        </div>
        
        <div class="FM_migration-stats-grid">
          <div class="FM_migration-stat-card FM_migration-stat-new">
            <p class="FM_migration-stat-number">11</p>
            <p class="FM_migration-stat-label">New Controls to Implement</p>
          </div>
          <div class="FM_migration-stat-card FM_migration-stat-modified">
            <p class="FM_migration-stat-number">24</p>
            <p class="FM_migration-stat-label">Modified Controls to Review</p>
          </div>
          <div class="FM_migration-stat-card FM_migration-stat-removed">
            <p class="FM_migration-stat-number">3</p>
            <p class="FM_migration-stat-label">Controls Removed</p>
          </div>
        </div>
      </div>
    </div>

    <!-- Recent Activity Feed -->
    <div class="FM_activity-feed-card">
      <div class="FM_activity-feed-header">
        <h3 class="FM_activity-feed-title">Recent Activity</h3>
      </div>
      <div class="FM_activity-feed-content">
        <div class="FM_activity-list">
          <div 
            v-for="activity in recentActivities" 
            :key="activity.id" 
            class="FM_activity-item"
          >
            <div :class="`FM_activity-icon ${getStatusClass(activity.status)}`">
              <i :class="getStatusIcon(activity.status)"></i>
            </div>
            <div class="FM_activity-content">
              <p class="FM_activity-action">{{ activity.action }}</p>
              <p class="FM_activity-time">{{ activity.time }}</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'FrameworkMigration',
  data() {
    return {
      recentActivities: [
        {
          id: 1,
          action: "A.5.1 Information Security Policies - Review completed",
          status: "completed",
          time: "2h ago"
        },
        {
          id: 2,
          action: "A.8.2 Access Rights Management - Gap identified",
          status: "warning",
          time: "1 day ago"
        },
        {
          id: 3,
          action: "A.12.1 Operational Procedures - Updated",
          status: "info",
          time: "2 days ago"
        },
        {
          id: 4,
          action: "A.14.1 Security in Development - In Progress",
          status: "info",
          time: "3 days ago"
        }
      ]
    }
  },
  methods: {
    navigateTo(path) {
      this.$router.push(path)
    },
    getStatusClass(status) {
      const statusClasses = {
        completed: "FM_activity-icon-completed",
        warning: "FM_activity-icon-warning",
        info: "FM_activity-icon-info"
      }
      return statusClasses[status] || "FM_activity-icon-info"
    },
    getStatusIcon(status) {
      const statusIcons = {
        completed: "fas fa-check-circle",
        warning: "fas fa-exclamation-triangle",
        info: "fas fa-clock"
      }
      return statusIcons[status] || "fas fa-clock"
    }
  }
}
</script>

<style scoped>
.FM_framework-migration-container {
  padding: 24px;
  max-width: 1200px;
  margin: 0 auto;
  margin-left: 280px;
}

.FM_framework-migration-header {
  margin-bottom: 32px;
}

.FM_framework-migration-title {
  font-size: 2rem;
  font-weight: 700;
  color: var(--text-primary);
  margin-bottom: 8px;
}

.FM_framework-migration-subtitle {
  color: var(--text-secondary);
  font-size: 1rem;
  line-height: 1.5;
}

.FM_action-cards-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 24px;
  margin-bottom: 32px;
}

.FM_action-card {
  background: var(--card-bg);
  border: 1px solid var(--border-color);
  border-radius: 12px;
  padding: 24px;
  cursor: pointer;
  transition: all 0.3s ease;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}

.FM_action-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.15);
}

.FM_action-card-icon {
  width: 60px;
  height: 60px;
  background: linear-gradient(135deg, var(--primary-color), var(--primary-hover));
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 16px;
}

.FM_action-card-icon i {
  font-size: 24px;
  color: white;
}

.FM_action-card-title {
  font-size: 1.25rem;
  font-weight: 600;
  color: var(--text-primary);
  margin-bottom: 8px;
}

.FM_action-card-description {
  color: var(--text-secondary);
  font-size: 0.875rem;
  line-height: 1.5;
  margin-bottom: 16px;
}

.FM_action-card-button {
  width: 100%;
  padding: 12px 16px;
  background: var(--primary-color);
  color: white;
  border: none;
  border-radius: 8px;
  font-weight: 500;
  cursor: pointer;
  transition: background-color 0.2s ease;
}

.FM_action-card-button:hover {
  background: var(--primary-hover);
}

.FM_action-card-button-outline {
  background: transparent;
  color: var(--primary-color);
  border: 2px solid var(--primary-color);
}

.FM_action-card-button-outline:hover {
  background: var(--primary-color);
  color: white;
}

.FM_migration-overview-card {
  background: var(--card-bg);
  border: 1px solid var(--border-color);
  border-radius: 12px;
  padding: 24px;
  margin-bottom: 32px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}

.FM_migration-overview-header {
  margin-bottom: 24px;
}

.FM_migration-overview-title {
  font-size: 1.25rem;
  font-weight: 600;
  color: var(--text-primary);
  display: flex;
  align-items: center;
  gap: 12px;
}

.FM_migration-status-badge {
  background: var(--primary-color);
  color: white;
  padding: 4px 12px;
  border-radius: 16px;
  font-size: 0.75rem;
  font-weight: 600;
}

.FM_progress-section {
  margin-bottom: 24px;
}

.FM_progress-info {
  display: flex;
  justify-content: space-between;
  margin-bottom: 8px;
}

.FM_progress-label {
  color: var(--text-secondary);
  font-weight: 500;
}

.FM_progress-percentage {
  color: var(--primary-color);
  font-weight: 600;
}

.FM_progress-bar {
  width: 100%;
  height: 16px;
  background: var(--secondary-color);
  border-radius: 8px;
  overflow: hidden;
}

.FM_progress-fill {
  height: 100%;
  background: var(--primary-color);
  transition: width 0.3s ease;
}

.FM_migration-stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 16px;
}

.FM_migration-stat-card {
  text-align: center;
  padding: 16px;
  border-radius: 8px;
  border: 1px solid var(--border-color);
}

.FM_migration-stat-new {
  background: rgba(34, 197, 94, 0.1);
  border-color: rgba(34, 197, 94, 0.3);
}

.FM_migration-stat-modified {
  background: rgba(59, 130, 246, 0.1);
  border-color: rgba(59, 130, 246, 0.3);
}

.FM_migration-stat-removed {
  background: rgba(239, 68, 68, 0.1);
  border-color: rgba(239, 68, 68, 0.3);
}

.FM_migration-stat-number {
  font-size: 2rem;
  font-weight: 700;
  margin-bottom: 4px;
}

.FM_migration-stat-new .FM_migration-stat-number {
  color: #22c55e;
}

.FM_migration-stat-modified .FM_migration-stat-number {
  color: var(--primary-color);
}

.FM_migration-stat-removed .FM_migration-stat-number {
  color: #ef4444;
}

.FM_migration-stat-label {
  color: var(--text-secondary);
  font-size: 0.875rem;
  font-weight: 500;
}

.FM_activity-feed-card {
  background: var(--card-bg);
  border: 1px solid var(--border-color);
  border-radius: 12px;
  padding: 24px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}

.FM_activity-feed-header {
  margin-bottom: 16px;
}

.FM_activity-feed-title {
  font-size: 1.25rem;
  font-weight: 600;
  color: var(--text-primary);
}

.FM_activity-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.FM_activity-item {
  display: flex;
  align-items: flex-start;
  gap: 16px;
  padding: 16px;
  background: var(--secondary-color);
  border: 1px solid var(--border-color);
  border-radius: 8px;
  transition: border-color 0.2s ease;
}

.FM_activity-item:hover {
  border-color: var(--primary-color);
}

.FM_activity-icon {
  width: 32px;
  height: 32px;
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.FM_activity-icon-completed {
  background: rgba(34, 197, 94, 0.1);
  color: #22c55e;
}

.FM_activity-icon-warning {
  background: rgba(245, 158, 11, 0.1);
  color: #f59e0b;
}

.FM_activity-icon-info {
  background: rgba(59, 130, 246, 0.1);
  color: var(--primary-color);
}

.FM_activity-content {
  flex: 1;
  min-width: 0;
}

.FM_activity-action {
  font-weight: 500;
  color: var(--text-primary);
  margin-bottom: 4px;
}

.FM_activity-time {
  color: var(--text-secondary);
  font-size: 0.875rem;
  font-weight: 500;
}

@media (max-width: 768px) {
  .FM_framework-migration-container {
    padding: 16px;
  }
  
  .FM_action-cards-grid {
    grid-template-columns: 1fr;
  }
  
  .FM_migration-stats-grid {
    grid-template-columns: 1fr;
  }
}
</style>
