import { accountsApi } from './api'

class AuthService {
  async register (userData) {
    try {
      const response = await accountsApi.post('register/', userData)
      if (response.data.token) {
        localStorage.setItem('authToken', response.data.token)
        localStorage.setItem('user', JSON.stringify(response.data.user))
      }
      return response.data
    } catch (error) {
      throw error.response?.data || error.message
    }
  }

  async login (credentials) {
    try {
      const response = await accountsApi.post('login/', credentials)
      if (response.data.token) {
        localStorage.setItem('authToken', response.data.token)
        localStorage.setItem('user', JSON.stringify(response.data.user))
      }
      return response.data
    } catch (error) {
      throw error.response?.data || error.message
    }
  }

  async logout () {
    try {
      await accountsApi.post('logout/')
    } catch (error) {
      console.error('Logout error:', error)
    } finally {
      localStorage.removeItem('authToken')
      localStorage.removeItem('user')
    }
  }

  async getCurrentUser () {
    try {
      const response = await accountsApi.get('current-user/')
      return response.data
    } catch (error) {
      throw error.response?.data || error.message
    }
  }

  async updateProfile (profileData) {
    try {
      const response = await accountsApi.put('profile/', profileData)
      // Update stored user data
      const currentUser = JSON.parse(localStorage.getItem('user') || '{}')
      const updatedUser = { ...currentUser, ...response.data }
      localStorage.setItem('user', JSON.stringify(updatedUser))
      return response.data
    } catch (error) {
      throw error.response?.data || error.message
    }
  }

  async changePassword (passwordData) {
    try {
      const response = await accountsApi.put('profile/change-password/', passwordData)
      return response.data
    } catch (error) {
      throw error.response?.data || error.message
    }
  }

  isAuthenticated () {
    return !!localStorage.getItem('authToken')
  }

  getStoredUser () {
    const user = localStorage.getItem('user')
    return user ? JSON.parse(user) : null
  }

  getToken () {
    return localStorage.getItem('authToken')
  }
}

export default new AuthService()
