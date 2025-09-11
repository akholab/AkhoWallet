import axios from 'axios'

export const accountsApi = axios.create({
  baseURL: 'http://127.0.0.1:8000/api/accounts/',
  headers: {
    'Content-Type': 'application/json'
  }
})

export const budgetApi = axios.create({
  baseURL: 'http://127.0.0.1:8000/api/budget/',
  headers: {
    'Content-Type': 'application/json'
  }
})

// Attach token to both clients
const attachAuthToken = (config) => {
  const token = localStorage.getItem('authToken')
  if (token) {
    config.headers.Authorization = `Token ${token}`
  }
  return config
}

accountsApi.interceptors.request.use(attachAuthToken, error => Promise.reject(error))
budgetApi.interceptors.request.use(attachAuthToken, error => Promise.reject(error))

const handleAuthError = (error) => {
  if (error.response?.status === 401) {
    localStorage.removeItem('authToken')
    localStorage.removeItem('user')
    window.location.href = '/login'
  }
  return Promise.reject(error)
}

accountsApi.interceptors.response.use(r => r, handleAuthError)
budgetApi.interceptors.response.use(r => r, handleAuthError)
