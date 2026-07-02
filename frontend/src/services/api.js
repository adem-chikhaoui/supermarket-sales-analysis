import axios from 'axios'

const API_BASE_URL = 'http://localhost:8000'

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'multipart/form-data'
  }
})

export const analyzeFile = async (file) => {
  try {
    const formData = new FormData()
    formData.append('file', file)

    const response = await apiClient.post('/api/analyze', formData)
    return response.data
  } catch (error) {
    if (error.response) {
      throw new Error(error.response.data.detail || 'Server error')
    } else if (error.request) {
      throw new Error('No response from server. Please check if backend is running.')
    } else {
      throw new Error('Error uploading file')
    }
  }
}

export const testConnection = async () => {
  try {
    const response = await apiClient.get('/api/test')
    return response.data
  } catch (error) {
    throw new Error('Cannot connect to backend')
  }
}
