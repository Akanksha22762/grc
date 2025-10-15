<template>
  <div class="access-denied-container">
    <div class="access-denied-card">
      <div class="access-denied-icon">
        <i class="fas fa-lock"></i>
      </div>
      
      <h1 class="access-denied-title">Access Denied</h1>
      
      <p class="access-denied-message">
        {{ accessDeniedInfo.message }}
      </p>
      
      <div class="access-denied-actions">
        <button @click="goBack" class="btn btn-secondary">
          <i class="fas fa-arrow-left"></i>
          Go Back
        </button>
        
        <button @click="goHome" class="btn btn-primary">
          <i class="fas fa-home"></i>
          Go Home
        </button>
        
        <button @click="contactAdmin" class="btn btn-outline">
          <i class="fas fa-envelope"></i>
          Contact Admin
        </button>
      </div>
      
      <div class="access-denied-info">
        <p><strong>Feature:</strong> {{ accessDeniedInfo.feature }}</p>
        <p><strong>User ID:</strong> {{ userInfo.userId || 'Not available' }}</p>
        <p><strong>Role:</strong> {{ userInfo.role || 'Not available' }}</p>
        <p><strong>Requested URL:</strong> {{ accessDeniedInfo.url || requestedUrl }}</p>
        <p v-if="accessDeniedInfo.timestamp"><strong>Time:</strong> {{ new Date(accessDeniedInfo.timestamp).toLocaleString() }}</p>
      </div>
    </div>
  </div>
</template>

<script>
import rbacService from '@/services/rbacService.js'

export default {
  name: 'AccessDenied',
  data() {
    return {
      userInfo: {
        userId: null,
        role: null
      },
      requestedUrl: '',
      accessDeniedInfo: {
        feature: 'this feature',
        message: 'You don\'t have permission to access this page. Please contact your administrator if you believe this is an error.',
        timestamp: null,
        url: ''
      }
    }
  },
  
  async mounted() {
    // Get user info from RBAC service
    try {
      this.userInfo.userId = rbacService.getUserId()
      this.userInfo.role = rbacService.getUserRole()
    } catch (error) {
      console.error('Error getting user info:', error)
    }
    
    // Get requested URL from route
    this.requestedUrl = this.$route.fullPath
    
    // Get access denied information from sessionStorage
    try {
      const accessDeniedData = sessionStorage.getItem('accessDeniedInfo')
      if (accessDeniedData) {
        this.accessDeniedInfo = JSON.parse(accessDeniedData)
        // Clear the sessionStorage after reading
        sessionStorage.removeItem('accessDeniedInfo')
      }
    } catch (error) {
      console.error('Error parsing access denied info:', error)
    }
  },
  
  methods: {
    goBack() {
      this.$router.go(-1)
    },
    
    goHome() {
      this.$router.push('/home')
    },
    
    contactAdmin() {
      // Import and use AccessUtils to show contact admin popup
      import('@/utils/accessUtils').then(({ AccessUtils }) => {
        AccessUtils.defaultContactAdmin()
      }).catch(error => {
        console.error('Error showing contact admin popup:', error)
        // Fallback to email
        window.location.href = 'mailto:admin@company.com?subject=Access Denied - Need Permission'
      })
    }
  }
}
</script>

<style scoped>
.access-denied-container {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  padding: 20px;
}

.access-denied-card {
  background: white;
  border-radius: 16px;
  padding: 48px;
  text-align: center;
  box-shadow: 0 20px 40px rgba(0, 0, 0, 0.1);
  max-width: 500px;
  width: 100%;
}

.access-denied-icon {
  font-size: 64px;
  color: #ef4444;
  margin-bottom: 24px;
}

.access-denied-title {
  font-size: 32px;
  font-weight: 700;
  color: #1f2937;
  margin-bottom: 16px;
}

.access-denied-message {
  font-size: 16px;
  color: #6b7280;
  line-height: 1.6;
  margin-bottom: 32px;
}

.access-denied-actions {
  display: flex;
  gap: 12px;
  justify-content: center;
  flex-wrap: wrap;
  margin-bottom: 32px;
}

.btn {
  padding: 12px 24px;
  border-radius: 8px;
  font-weight: 500;
  text-decoration: none;
  display: inline-flex;
  align-items: center;
  gap: 8px;
  cursor: pointer;
  transition: all 0.2s;
  border: none;
  font-size: 14px;
}

.btn-primary {
  background: #3b82f6;
  color: white;
}

.btn-primary:hover {
  background: #2563eb;
  transform: translateY(-1px);
}

.btn-secondary {
  background: #6b7280;
  color: white;
}

.btn-secondary:hover {
  background: #4b5563;
  transform: translateY(-1px);
}

.btn-outline {
  background: transparent;
  color: #3b82f6;
  border: 2px solid #3b82f6;
}

.btn-outline:hover {
  background: #3b82f6;
  color: white;
  transform: translateY(-1px);
}

.access-denied-info {
  background: #f9fafb;
  border-radius: 8px;
  padding: 20px;
  text-align: left;
  margin-top: 24px;
}

.access-denied-info p {
  margin: 8px 0;
  font-size: 14px;
  color: #4b5563;
}

.access-denied-info strong {
  color: #1f2937;
}

@media (max-width: 640px) {
  .access-denied-card {
    padding: 32px 24px;
  }
  
  .access-denied-actions {
    flex-direction: column;
  }
  
  .btn {
    width: 100%;
    justify-content: center;
  }
}
</style>
