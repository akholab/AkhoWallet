import { createStore } from 'vuex'
import authService from '@/services/auth'

export default createStore({
  state: {
    user: authService.getStoredUser(),
    isAuthenticated: authService.isAuthenticated(),
    loading: false,
    error: null
  },
  getters: {
    isAuthenticated: (state) => state.isAuthenticated,
    currentUser: (state) => state.user,
    isLoading: (state) => state.loading,
    authError: (state) => state.error
  },
  mutations: {
    SET_USER (state, user) {
      state.user = user
      state.isAuthenticated = !!user
    },
    SET_LOADING (state, loading) {
      state.loading = loading
    },
    SET_ERROR (state, error) {
      state.error = error
    },
    CLEAR_ERROR (state) {
      state.error = null
    },
    CLEAR_AUTH (state) {
      state.user = null
      state.isAuthenticated = false
      state.error = null
    }
  },
  actions: {
    async login ({ commit }, credentials) {
      commit('SET_LOADING', true)
      commit('CLEAR_ERROR')

      try {
        const response = await authService.login(credentials)
        commit('SET_USER', response.user)
        return response
      } catch (error) {
        commit('SET_ERROR', error)
        throw error
      } finally {
        commit('SET_LOADING', false)
      }
    },

    async register ({ commit }, userData) {
      commit('SET_LOADING', true)
      commit('CLEAR_ERROR')

      try {
        const response = await authService.register(userData)
        commit('SET_USER', response.user)
        return response
      } catch (error) {
        commit('SET_ERROR', error)
        throw error
      } finally {
        commit('SET_LOADING', false)
      }
    },

    async logout ({ commit }) {
      commit('SET_LOADING', true)

      try {
        await authService.logout()
        commit('CLEAR_AUTH')
      } catch (error) {
        console.error('Logout error:', error)
        commit('CLEAR_AUTH')
      } finally {
        commit('SET_LOADING', false)
      }
    },

    async getCurrentUser ({ commit }) {
      commit('SET_LOADING', true)
      commit('CLEAR_ERROR')

      try {
        const user = await authService.getCurrentUser()
        commit('SET_USER', user)
        return user
      } catch (error) {
        commit('SET_ERROR', error)
        commit('CLEAR_AUTH')
        throw error
      } finally {
        commit('SET_LOADING', false)
      }
    },

    async updateProfile ({ commit }, profileData) {
      commit('SET_LOADING', true)
      commit('CLEAR_ERROR')

      try {
        const user = await authService.updateProfile(profileData)
        commit('SET_USER', user)
        return user
      } catch (error) {
        commit('SET_ERROR', error)
        throw error
      } finally {
        commit('SET_LOADING', false)
      }
    },

    async changePassword ({ commit }, passwordData) {
      commit('SET_LOADING', true)
      commit('CLEAR_ERROR')

      try {
        const response = await authService.changePassword(passwordData)
        return response
      } catch (error) {
        commit('SET_ERROR', error)
        throw error
      } finally {
        commit('SET_LOADING', false)
      }
    },

    clearError ({ commit }) {
      commit('CLEAR_ERROR')
    }
  },
  modules: {
  }
})
