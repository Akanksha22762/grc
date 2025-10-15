<template>
  <div id="app">
    <div v-if="isAuthenticated" class="app-container">
      <!-- Show Sidebar on all pages including home -->
      <Sidebar />
      <!-- Global Navbar for all authenticated pages -->
      <GlobalNavbar />
      <div class="main-content with-sidebar">
        <router-view></router-view>
      </div>
    </div>
    <div v-else class="login-container">
      <router-view></router-view>
    </div>
    <PopupModal />
  </div>
</template>

<script>
import Sidebar from './components/Policy/Sidebar.vue'
import GlobalNavbar from './components/GlobalNavbar.vue'
import PopupModal from './modules/popup/PopupModal.vue';

export default {
  name: 'App',
  components: {
    Sidebar,
    GlobalNavbar,
    PopupModal
  },
  data() {
    return {
      isAuthenticated: false
    }
  },
  created() {
    // Clear any stale authentication data on app load
    this.clearStaleAuthData()
    
    // Check authentication status on app load
    this.checkAuthStatus()
    
    // Listen for auth changes
    window.addEventListener('authChanged', this.checkAuthStatus)
  },
  beforeUnmount() {
    window.removeEventListener('authChanged', this.checkAuthStatus)
  },
  methods: {
    clearStaleAuthData() {
      // Clear any stale authentication data that might cause issues
      const hasValidToken = localStorage.getItem('access_token')
      const hasValidUserId = localStorage.getItem('user_id')
      const isLoggedIn = localStorage.getItem('is_logged_in') === 'true'
      
      // If we have partial auth data (incomplete), clear it
      if ((hasValidToken && !hasValidUserId) || (hasValidUserId && !hasValidToken) || (hasValidToken && !isLoggedIn)) {
        console.log('🧹 Clearing stale authentication data')
        localStorage.removeItem('access_token')
        localStorage.removeItem('user_id')
        localStorage.removeItem('is_logged_in')
        localStorage.removeItem('user_email')
        localStorage.removeItem('user_name')
      }
    },
    
    checkAuthStatus() {
      // Check if user is authenticated by looking for JWT token and user data
      const accessToken = localStorage.getItem('access_token')
      const userId = localStorage.getItem('user_id')
      const isLoggedIn = localStorage.getItem('is_logged_in') === 'true'
      
      // User is authenticated if they have a valid token, user ID, and are marked as logged in
      this.isAuthenticated = !!(accessToken && userId && isLoggedIn)
      
      console.log('🔐 Authentication check:', {
        hasToken: !!accessToken,
        hasUserId: !!userId,
        isLoggedIn: isLoggedIn,
        isAuthenticated: this.isAuthenticated
      })
    }
  }
}
</script>

<style>
body {
  margin: 0;
  font-family: Arial, Helvetica, sans-serif;
}

#app {
  font-family: Avenir, Helvetica, Arial, sans-serif;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
  color: #2c3e50;
  min-height: 100vh;
}

.app-container {
  display: flex;
  min-height: 100vh;
}

.main-content {
  flex: 1;
  background-color: #f5f5f5;
}

.main-content.with-sidebar {
  padding: 20px;
  margin-left: 20px; /* Account for sidebar width */
  padding-top: 80px; /* Account for fixed navbar height */
}

.login-container {
  min-height: 100vh;
}
</style>