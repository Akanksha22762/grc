import axios from 'axios'
import { API_BASE_URL } from '../config/api.js'
import eventBus, { LOGOUT_EVENT, LOGIN_EVENT } from '../utils/eventBus.js'

class AuthService {
    constructor() {
        this.baseURL = API_BASE_URL
        this.accessToken = localStorage.getItem('access_token')
        this.refreshToken = localStorage.getItem('refresh_token')
        this.isLoggingOut = false // Flag to prevent refresh during logout
        this.isRefreshing = false // Flag to prevent multiple simultaneous refresh attempts
        this.failedRefreshAttempts = 0 // Track failed refresh attempts
        this.maxRefreshAttempts = 3 // Maximum number of refresh attempts
        this.setupAxiosInterceptors()
    }

    setupAxiosInterceptors() {
        // Request interceptor to add JWT token
        axios.interceptors.request.use(
            async (config) => {
                // Don't add token if we're in the process of logging out
                if (this.isLoggingOut) {
                    return Promise.reject(new Error('Logging out'))
                }
                
                // Check if token is expired and refresh if needed
                await this.checkAndRefreshToken()
                
                const token = localStorage.getItem('access_token')
                if (token) {
                    config.headers.Authorization = `Bearer ${token}`
                    console.log(`🔐 [AuthService] Adding JWT token to request: ${config.method.toUpperCase()} ${config.url}`)
                } else {
                    console.warn(`⚠️ [AuthService] No JWT token found for request: ${config.method.toUpperCase()} ${config.url}`)
                }
                return config
            },
            (error) => {
                return Promise.reject(error)
            }
        )

        // Response interceptor - DISABLED TO PREVENT INFINITE LOOP
        axios.interceptors.response.use(
            (response) => {
                return response
            },
            async (error) => {
                // DISABLED: No automatic token refresh to prevent infinite loops
                console.log('🛡️ Auth interceptor disabled - ignoring 401 errors to prevent infinite loops')
                return Promise.reject(error)
            }
        )
    }

    async login(username, password, loginType = 'username') {
        try {
            // Reset flags on login
            this.isLoggingOut = false
            this.isRefreshing = false
            this.failedRefreshAttempts = 0
            
            // ========================================
            // LICENSE VALIDATION PROCESS - AUTH SERVICE
            // ========================================
            // Step 1: Send login request to backend which will validate license
            console.log('🔐 LICENSE VALIDATION: Sending login request to backend for license validation...')
            const response = await axios.post(`${this.baseURL}/api/jwt/login/`, {
                username,
                password,
                login_type: loginType
            })

            if (response.data.status === 'success') {
                const { access_token, refresh_token, access_token_expires, refresh_token_expires, user, license_verified } = response.data
                
                // Step 2: Check if license validation was successful from backend response
                console.log('🔐 LICENSE VALIDATION: Backend response received:', {
                    license_verified: license_verified,
                    has_license_key: !!user.license_key,
                    license_key_preview: user.license_key ? `${user.license_key.substring(0, 10)}...` : 'None'
                })
                
                // Store tokens
                localStorage.setItem('access_token', access_token)
                localStorage.setItem('refresh_token', refresh_token)
                localStorage.setItem('access_token_expires', access_token_expires)
                localStorage.setItem('refresh_token_expires', refresh_token_expires)
                
                // Store user info
                localStorage.setItem('user', JSON.stringify(user))
                localStorage.setItem('user_id', user.UserId.toString())
                localStorage.setItem('user_email', user.Email)
                localStorage.setItem('user_name', user.UserName)
                localStorage.setItem('user_full_name', `${user.FirstName} ${user.LastName}`)
                localStorage.setItem('isAuthenticated', 'true')
                localStorage.setItem('is_logged_in', 'true')
                
                // Update axios default headers
                axios.defaults.headers.common['Authorization'] = `Bearer ${access_token}`
                
                // Initialize RBAC service
                try {
                    const { default: rbacService } = await import('./rbacService.js')
                    await rbacService.initialize()
                    console.log('🔐 RBAC service initialized after login')
                } catch (error) {
                    console.error('❌ Error initializing RBAC service:', error)
                }
                
                // Emit login event
                eventBus.emit(LOGIN_EVENT, { user })
                
                console.log('🔐 JWT Login successful!', {
                    user_id: user.UserId,
                    email: user.Email,
                    username: user.UserName
                })
                
                // Step 3: Return success with license validation status
                console.log('✅ LICENSE VALIDATION: Returning successful login with license verification status')
                return {
                    success: true,
                    user,
                    license_verified: license_verified, // Include license validation status
                    tokens: {
                        access: access_token,
                        refresh: refresh_token,
                        access_token_expires: access_token_expires,
                        refresh_token_expires: refresh_token_expires
                    }
                }
            } else {
                throw new Error(response.data.message || 'Login failed')
            }
        } catch (error) {
            console.error('❌ JWT Login error:', error)
            throw error
        }
    }

    async checkAndRefreshToken() {
        try {
            const accessTokenExpires = localStorage.getItem('access_token_expires')
            if (!accessTokenExpires) {
                console.warn('⚠️ No access token expiration found')
                return false
            }

            const expirationTime = new Date(accessTokenExpires)
            const currentTime = new Date()
            const timeUntilExpiration = expirationTime.getTime() - currentTime.getTime()
            
            // Refresh token if it expires in less than 5 minutes
            if (timeUntilExpiration < 5 * 60 * 1000) {
                console.log('🔄 Access token expires soon, refreshing...')
                return await this.refreshAccessToken()
            }
            
            return false
        } catch (error) {
            console.error('❌ Error checking token expiration:', error)
            return false
        }
    }

    async refreshAccessToken() {
        try {
            // Don't refresh if we're logging out or already refreshing
            if (this.isLoggingOut || this.isRefreshing) {
                return false
            }

            this.isRefreshing = true

            const refreshToken = localStorage.getItem('refresh_token')
            if (!refreshToken) {
                throw new Error('No refresh token available')
            }

            const response = await axios.post(`${this.baseURL}/api/jwt/refresh/`, {
                refresh_token: refreshToken
            })

            if (response.data.status === 'success') {
                const { access_token, access_token_expires } = response.data
                
                // Update stored tokens
                localStorage.setItem('access_token', access_token)
                localStorage.setItem('access_token_expires', access_token_expires)
                
                // Update axios default headers
                axios.defaults.headers.common['Authorization'] = `Bearer ${access_token}`
                
                console.log('🔄 JWT token refreshed successfully')
                return true
            } else {
                throw new Error(response.data.message || 'Token refresh failed')
            }
        } catch (error) {
            console.error('❌ JWT token refresh error:', error)
            return false
        } finally {
            this.isRefreshing = false
        }
    }

    async logout() {
        try {
            // Set logout flag to prevent refresh attempts
            this.isLoggingOut = true
            this.isRefreshing = false
            
            // Emit logout event before clearing data
            eventBus.emit(LOGOUT_EVENT, {})
            
            const token = localStorage.getItem('access_token')
            if (token) {
                // Call logout endpoint
                await axios.post(`${this.baseURL}/api/jwt/logout/`, {}, {
                    headers: { Authorization: `Bearer ${token}` }
                })
            }
        } catch (error) {
            console.warn('Logout API call failed, but continuing with local cleanup:', error)
        } finally {
            // Clear all stored data
            this.clearAuthData()
            // Reset flags
            this.isLoggingOut = false
            this.isRefreshing = false
            this.failedRefreshAttempts = 0
        }
    }

    forceLogout() {
        // COMPLETELY DISABLED: No automatic logout
        console.log('🛡️ Force logout disabled - user will not be logged out automatically')
        // Do nothing - user stays logged in
    }

    clearAuthData() {
        // Clear tokens
        localStorage.removeItem('access_token')
        localStorage.removeItem('refresh_token')
        localStorage.removeItem('access_token_expires')
        localStorage.removeItem('refresh_token_expires')
        
        // Clear user data
        localStorage.removeItem('user')
        localStorage.removeItem('user_id')
        localStorage.removeItem('user_email')
        localStorage.removeItem('user_name')
        localStorage.removeItem('user_full_name')
        localStorage.removeItem('isAuthenticated')
        localStorage.removeItem('is_logged_in')
        localStorage.removeItem('remember_me')
        
        // Clear axios headers
        delete axios.defaults.headers.common['Authorization']
        
        // Clear RBAC service data
        try {
            const { default: rbacService } = require('./rbacService.js')
            rbacService.clearUserData()
        } catch (error) {
            console.error('❌ Error clearing RBAC data:', error)
        }
        
        console.log('🧹 Auth data cleared')
    }

    async verifyToken() {
        try {
            const token = localStorage.getItem('access_token')
            if (!token) {
                return false
            }

            const response = await axios.get(`${this.baseURL}/api/jwt/verify/`, {
                headers: { Authorization: `Bearer ${token}` }
            })

            return response.data.status === 'success'
        } catch (error) {
            console.error('❌ Token verification failed:', error)
            return false
        }
    }

    isAuthenticated() {
        // Check if user has valid authentication data
        const token = localStorage.getItem('access_token')
        const user = localStorage.getItem('user')
        const isLoggedIn = localStorage.getItem('is_logged_in')
        
        const isAuth = !!(token && user && isLoggedIn === 'true')
        console.log(`🔐 [AuthService] Authentication check: ${isAuth} (token: ${!!token}, user: ${!!user}, logged_in: ${isLoggedIn})`)
        return isAuth
    }

    getCurrentUser() {
        const userStr = localStorage.getItem('user')
        return userStr ? JSON.parse(userStr) : null
    }

    getAccessToken() {
        return localStorage.getItem('access_token')
    }

    getRefreshToken() {
        return localStorage.getItem('refresh_token')
    }

    isNonCriticalEndpoint(url) {
        // List of endpoints that should not trigger logout on 401 errors
        const nonCriticalEndpoints = [
            '/api/frameworks/',
            '/api/policy-categories/',
            '/api/user-role/',
            '/api/entities/',
            '/api/users/',
            '/api/departments/',
            '/api/users-for-reviewer-selection/',
            '/api/notifications/',
            '/api/current-user/',
            '/api/custom-users/',
            '/api/get-notifications/',
            '/api/policies/',
            '/api/compliance/',
            '/api/incident/',
            '/api/risk/',
            '/api/audit/',
            '/api/all-policies/',
            '/api/framework-versions/',
            '/api/policy-versions/',
            '/api/subpolicies/',
            '/api/compliances/',
            '/api/rbac/roles/',
            '/api/rbac/users-for-dropdown/',
            '/api/rbac/permissions/',
            '/api/rbac/user-permissions/'
        ]
        
        return nonCriticalEndpoints.some(endpoint => url.includes(endpoint))
    }

    // Legacy session-based authentication (for backward compatibility)
    async sessionLogin(username, password, loginType = 'username') {
        try {
            const response = await axios.post(`${this.baseURL}/api/login/`, {
                username,
                password,
                login_type: loginType
            })

            if (response.data && response.data.user) {
                localStorage.setItem('isAuthenticated', 'true')
                localStorage.setItem('user', JSON.stringify(response.data.user))
                localStorage.setItem('user_id', response.data.user.id.toString())
                localStorage.setItem('user_email', response.data.user.email)
                localStorage.setItem('user_name', response.data.user.username)
                localStorage.setItem('user_full_name', `${response.data.user.firstName} ${response.data.user.lastName}`)
                localStorage.setItem('is_logged_in', 'true')
                
                console.log('🔐 Session Login successful!', {
                    user_id: response.data.user.id,
                    email: response.data.user.email,
                    username: response.data.user.username
                })
                
                return {
                    success: true,
                    user: response.data.user
                }
            } else {
                throw new Error('Invalid response from server')
            }
        } catch (error) {
            console.error('❌ Session Login error:', error)
            throw error
        }
    }

    async sessionLogout() {
        try {
            await axios.post(`${this.baseURL}/api/logout/`)
        } catch (error) {
            console.warn('Session logout API call failed, but continuing with local cleanup:', error)
        } finally {
            this.clearAuthData()
        }
    }
}

// Create singleton instance
const authService = new AuthService()

export default authService
