import axios from 'axios'

const API_BASE_URL = 'http://localhost:8000/api/wallet'

// Create axios instance with default config
const bankApi = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

// Add request interceptor to include auth token
bankApi.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('authToken')
    if (token) {
      config.headers.Authorization = `Token ${token}`
    }
    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

// Add response interceptor for error handling
bankApi.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // Token expired or invalid
      localStorage.removeItem('authToken')
      localStorage.removeItem('user')
      window.location.href = '/login'
    }
    return Promise.reject(error)
  }
)

export const bankService = {
  // Get all banks for the current user
  async getBanks() {
    try {
      const response = await bankApi.get('/banks/')
      return response.data
    } catch (error) {
      console.error('Error fetching banks:', error)
      throw error
    }
  },

  // Get a specific bank by ID
  async getBank(id) {
    try {
      const response = await bankApi.get(`/banks/${id}/`)
      return response.data
    } catch (error) {
      console.error('Error fetching bank:', error)
      throw error
    }
  },

  // Create a new bank account
  async createBank(bankData) {
    try {
      const response = await bankApi.post('/banks/', bankData)
      return response.data
    } catch (error) {
      console.error('Error creating bank:', error)
      throw error
    }
  },

  // Update a bank account
  async updateBank(id, bankData) {
    try {
      const response = await bankApi.patch(`/banks/${id}/`, bankData)
      return response.data
    } catch (error) {
      console.error('Error updating bank:', error)
      throw error
    }
  },

  // Delete a bank account (soft delete)
  async deleteBank(id) {
    try {
      const response = await bankApi.delete(`/banks/${id}/`)
      return response.data
    } catch (error) {
      console.error('Error deleting bank:', error)
      throw error
    }
  },

  // Get bank summary statistics
  async getBankSummary() {
    try {
      const response = await bankApi.get('/banks/summary/')
      return response.data
    } catch (error) {
      console.error('Error fetching bank summary:', error)
      throw error
    }
  }
}

export default bankService
