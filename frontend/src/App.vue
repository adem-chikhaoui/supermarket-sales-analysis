<template>
  <div class="min-h-screen bg-gray-50">
    <!-- Sidebar -->
    <Sidebar :currentView="currentView" @navigate="handleNavigate" />

    <!-- Main Content Area -->
    <div class="ml-64">
      <!-- Topbar -->
      <Topbar 
        :title="pageTitle" 
        :subtitle="pageSubtitle" 
      />

      <!-- Page Content -->
      <main class="pt-16 min-h-screen">
        <div class="p-8">
          
          <!-- Upload View -->
          <div v-if="currentView === 'upload'">
            <FileUpload 
              @file-uploaded="handleFileUploaded" 
              :loading="loading"
            />

            <!-- Loading State -->
            <div v-if="loading" class="bg-white rounded-xl shadow-sm border border-gray-200 p-12 text-center">
              <div class="relative inline-block">
                <div class="animate-spin rounded-full h-16 w-16 border-4 border-gray-200"></div>
                <div class="animate-spin rounded-full h-16 w-16 border-t-4 border-blue-600 absolute top-0 left-0"></div>
              </div>
              <p class="mt-6 text-lg font-medium text-gray-900">Analyzing your data...</p>
              <p class="mt-2 text-sm text-gray-500">Please wait a moment</p>
            </div>

            <!-- Error Message -->
            <div v-if="error" class="bg-red-50 border border-red-200 rounded-xl p-4 flex items-start gap-3">
              <svg class="w-5 h-5 text-red-600 mt-0.5" fill="currentColor" viewBox="0 0 20 20">
                <path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM8.707 7.293a1 1 0 00-1.414 1.414L8.586 10l-1.293 1.293a1 1 0 101.414 1.414L10 11.414l1.293 1.293a1 1 0 001.414-1.414L11.414 10l1.293-1.293a1 1 0 00-1.414-1.414L10 8.586 8.707 7.293z" clip-rule="evenodd" />
              </svg>
              <div>
                <p class="font-medium text-red-900">Error</p>
                <p class="text-sm text-red-700 mt-1">{{ error }}</p>
              </div>
            </div>
          </div>

          <!-- Dashboard View -->
          <div v-if="currentView === 'dashboard'">
            <Dashboard v-if="analysisData" :data="analysisData" />
            
            <!-- Empty State -->
            <div v-else class="bg-white rounded-xl shadow-sm border border-gray-200 p-12 text-center">
              <svg class="mx-auto h-16 w-16 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 13h6m-3-3v6m5 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
              </svg>
              <h3 class="mt-4 text-lg font-medium text-gray-900">No data yet</h3>
              <p class="mt-2 text-sm text-gray-500">Upload a CSV file to see analytics</p>
              <button 
                @click="currentView = 'upload'"
                class="mt-6 inline-flex items-center gap-2 px-4 py-2 bg-blue-600 text-white text-sm font-medium rounded-lg hover:bg-blue-700 transition-colors"
              >
                <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 16a4 4 0 01-.88-7.903A5 5 0 1115.9 6L16 6a5 5 0 011 9.9M15 13l-3-3m0 0l-3 3m3-3v12" />
                </svg>
                Upload Data
              </button>
            </div>
          </div>

        </div>
      </main>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import Sidebar from './components/Sidebar.vue'
import Topbar from './components/Topbar.vue'
import FileUpload from './components/FileUpload.vue'
import Dashboard from './components/Dashboard.vue'
import { analyzeFile } from './services/api'

const loading = ref(false)
const error = ref(null)
const analysisData = ref(null)
const currentView = ref('dashboard')

const pageTitle = computed(() => {
  return currentView.value === 'dashboard' ? 'Dashboard' : 'Upload Data'
})

const pageSubtitle = computed(() => {
  return currentView.value === 'dashboard' ? 'View your sales analytics' : 'Import CSV files for analysis'
})

const handleNavigate = (view) => {
  currentView.value = view
  error.value = null
}

const handleFileUploaded = async (file) => {
  loading.value = true
  error.value = null

  try {
    const data = await analyzeFile(file)
    analysisData.value = data
    currentView.value = 'dashboard'
  } catch (err) {
    error.value = err.message || 'Failed to analyze file. Please try again.'
  } finally {
    loading.value = false
  }
}
</script>
