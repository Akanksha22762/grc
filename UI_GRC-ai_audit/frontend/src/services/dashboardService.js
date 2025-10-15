import axios from 'axios';
import { API_BASE_URL } from '../config/api.js';

const API_BASE = `${API_BASE_URL}/api`; // Use centralized API configuration

// Configure axios to include JWT token in requests
const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json'
  }
});

// Add request interceptor to include JWT token
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('access_token') || localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export default {
    async getDashboardSummary() {
        try {
            const summaryRes = await api.get(`${API_BASE}/policy-dashboard/`);
            return {
                data: {
                    ...summaryRes.data,
                    policies: Array.isArray(summaryRes.data.policies) ? summaryRes.data.policies : []
                }
            };
        } catch (error) {
            console.error('Error fetching dashboard data:', error);
            return {
                data: {
                    total_policies: 0,
                    active_policies: 0,
                    inactive_policies: 0,
                    total_subpolicies: 0,
                    active_subpolicies: 0,
                    approval_rate: 0,
                    policies: []
                }
            };
        }
    },
    getPolicyAnalytics(params) {
        return api.get(`${API_BASE}/policy-analytics/`, {
            params: params
        });
    },
    getPolicyStatusDistribution() {
      return api.get(`${API_BASE}/policy-status-distribution/`);
    },
    getReviewerWorkload() {
      return api.get(`${API_BASE}/reviewer-workload/`);
    },
    getRecentPolicyActivity() {
      return api.get(`${API_BASE}/recent-policy-activity/`);
    },
    getAvgApprovalTime() {
      return api.get(`${API_BASE}/avg-policy-approval-time/`);
    },
    getAllPolicies() {
        return api.get(`${API_BASE}/policies/`);
    },
    // Get all frameworks
    getAllFrameworks() {
        return api.get(`${API_BASE}/frameworks/?include_all_status=true`);
    },
    // New: Get policies by framework
    getPoliciesByFramework(frameworkId) {
        return api.get(`${API_BASE}/frameworks/${frameworkId}/policies/list/`);
    },
    // New: Get framework status distribution
    getFrameworkStatusDistribution(params = {}) {
        const queryString = new URLSearchParams(params).toString();
        const url = queryString ? `${API_BASE}/framework-status-distribution/?${queryString}` : `${API_BASE}/framework-status-distribution/`;
        return api.get(url);
    }
  };
  