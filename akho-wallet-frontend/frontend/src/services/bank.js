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
  // Get all banks (financial institutions)
  async getBanks() {
    try {
      const response = await bankApi.get('/banks/')
      return response.data
    } catch (error) {
      console.error('Error fetching banks:', error)
      throw error
    }
  },

  // Create a new bank
  async createBank(bankData) {
    try {
      const response = await bankApi.post('/banks/', bankData)
      return response.data
    } catch (error) {
      console.error('Error creating bank:', error)
      throw error
    }
  },

  // Update an existing bank
  async updateBank(id, bankData) {
    try {
      const response = await bankApi.patch(`/banks/${id}/`, bankData)
      return response.data
    } catch (error) {
      console.error('Error updating bank:', error)
      throw error
    }
  },

  // Delete a bank
  async deleteBank(id) {
    try {
      const response = await bankApi.delete(`/banks/${id}/`)
      return response.data
    } catch (error) {
      console.error('Error deleting bank:', error)
      throw error
    }
  },

  // Get all bank accounts for the current user
  async getBankAccounts() {
    try {
      const response = await bankApi.get('/bank-accounts/')
      return response.data
    } catch (error) {
      console.error('Error fetching bank accounts:', error)
      throw error
    }
  },

  // Get a specific bank account by ID
  async getBankAccount(id) {
    try {
      const response = await bankApi.get(`/bank-accounts/${id}/`)
      return response.data
    } catch (error) {
      console.error('Error fetching bank account:', error)
      throw error
    }
  },

  // Create a new bank account
  async createBankAccount(bankAccountData) {
    try {
      const response = await bankApi.post('/bank-accounts/', bankAccountData)
      return response.data
    } catch (error) {
      console.error('Error creating bank account:', error)
      throw error
    }
  },

  // Update a bank account
  async updateBankAccount(id, bankAccountData) {
    try {
      const response = await bankApi.patch(`/bank-accounts/${id}/`, bankAccountData)
      return response.data
    } catch (error) {
      console.error('Error updating bank account:', error)
      throw error
    }
  },

  // Delete a bank account (soft delete)
  async deleteBankAccount(id) {
    try {
      const response = await bankApi.delete(`/bank-accounts/${id}/`)
      return response.data
    } catch (error) {
      console.error('Error deleting bank account:', error)
      throw error
    }
  },

  // Get bank account summary statistics
  async getBankSummary() {
    try {
      const response = await bankApi.get('/bank-accounts/summary/')
      return response.data
    } catch (error) {
      console.error('Error fetching bank summary:', error)
      throw error
    }
  }
}

export default bankService
