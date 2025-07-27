import axios, { AxiosResponse } from 'axios'
import { ValidationResult, HealthStatus, ApiResponse } from '../types'

const API_BASE_URL = 'http://localhost:8000/api'

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 120000, // Increased to 2 minutes for ML processing
  headers: {
    'Content-Type': 'application/json',
  },
})

apiClient.interceptors.request.use(
  (config) => {
    console.log(`Making ${config.method?.toUpperCase()} request to ${config.url}`)
    return config
  },
  (error) => {
    console.error('Request error:', error)
    return Promise.reject(error)
  }
)

apiClient.interceptors.response.use(
  (response: AxiosResponse) => {
    console.log(`Response from ${response.config.url}:`, response.status)
    return response
  },
  (error) => {
    console.error('Response error:', error.response?.data || error.message)
    return Promise.reject(error)
  }
)

export const healthApi = {
  checkHealth: async (): Promise<HealthStatus> => {
    const response = await apiClient.get<HealthStatus>('/health/')
    return response.data
  },
}

export const validationApi = {
  validateImage: async (imageFile: File): Promise<ValidationResult> => {
    const formData = new FormData()
    formData.append('image', imageFile)

    const response = await apiClient.post<ValidationResult>('/validate-image/', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
      onUploadProgress: (progressEvent) => {
        if (progressEvent.total) {
          const percentCompleted = Math.round((progressEvent.loaded * 100) / progressEvent.total)
          console.log(`Upload progress: ${percentCompleted}%`)
        }
      },
    })

    return response.data
  },

  getApiDocumentation: async () => {
    const response = await apiClient.get('/validate-image/')
    return response.data
  },
}

export const handleApiError = (error: any): string => {
  if (error.response) {
    const status = error.response.status
    const data = error.response.data

    if (status === 400) {
      return data.error || 'Invalid request. Please check your input.'
    } else if (status === 413) {
      return 'File too large. Please select a smaller image.'
    } else if (status === 415) {
      return 'Unsupported file type. Please upload a JPEG, PNG, or WEBP image.'
    } else if (status === 500) {
      return data.error || 'Server error. Please try again later.'
    } else if (status >= 500) {
      return 'Server is temporarily unavailable. Please try again later.'
    }

    return data.error || data.message || `Request failed with status ${status}`
  } else if (error.request) {
    return 'Unable to connect to the server. Please check your internet connection.'
  } else {
    return error.message || 'An unexpected error occurred.'
  }
}

export default apiClient
