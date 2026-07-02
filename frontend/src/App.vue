<template>
  <div class="min-h-screen bg-gray-50">
    <!-- Top Navbar -->
    <Navbar />

    <!-- Sidebar -->
    <Sidebar :currentView="currentView" @navigate="handleNavigate" />

    <!-- Main Content -->
    <main class="pt-16 pl-64">
      <div class="p-8">
        
        <!-- Page Header (only show title, no duplicate buttons) -->
        <div class="mb-8">
          <h1 class="text-2xl font-semibold text-gray-900">
            {{ currentView === 'dashboard' ? 'Dashboard' : currentView === 'upload' ? 'Upload Data' : 'Analytics' }}
          </h1>
          <p class="text-sm text-gray-500 mt-1">
            {{ currentView === 'dashboard' ? 'Overview of your sales analytics' : currentView === 'upload' ? 'Import your sales CSV file' : 'Advanced analytics coming soon' }}
          </p>
        </div>

        <!-- Upload View -->
        <div v-if="currentView === 'upload'">
          <FileUpload 
            @file-uploaded="handleFileUploaded" 
            :loading="loading"
          />

          <!-- Loading State -->
          <div v-if="loading" class="card p-12 text-center mt-6">
            <div class="relative inline-block mb-4">
              <div class="animate-spin rounded-full h-16 w-16 border-4 border-gray-200"></div>
              <div class="animate-spin rounded-full h-16 w-16 border-t-4 border-indigo-600 absolute top-0 left-0"></div>
            </div>
            <p class="text-lg font-medium text-gray-900">Analyzing your data...</p>
            <p class="text-sm text-gray-500 mt-1">This will only take a moment</p>
          </div>

          <!-- Error Message -->
          <div v-if="error" class="card p-4 border-red-200 bg-red-50 mt-6">
            <div class="flex items-start gap-3">
              <svg class="w-5 h-5 text-red-600 mt-0.5" fill="currentColor" viewBox="0 0 20 20">
                <path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM8.707 7.293a1 1 0 00-1.414 1.414L8.586 10l-1.293 1.293a1 1 0 101.414 1.414L10 11.414l1.293 1.293a1 1 0 001.414-1.414L11.414 10l1.293-1.293a1 1 0 00-1.414-1.414L10 8.586 8.707 7.293z" clip-rule="evenodd" />
              </svg>
              <div>
                <p class="font-medium text-red-900">Error</p>
                <p class="text-sm text-red-700 mt-1">{{ error }}</p>
              </div>
            </div>
          </div>
        </div>

        <!-- Dashboard View -->
        <div v-if="currentView === 'dashboard'">
          <Dashboard v-if="analysisData" :data="analysisData" />
          
          <!-- Empty State -->
          <div v-else class="card p-16 text-center">
            <svg class="mx-auto h-16 w-16 text-gray-300" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 13h6m-3-3v6m5 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
            </svg>
            <h3 class="mt-4 text-lg font-medium text-gray-900">No data yet</h3>
            <p class="mt-2 text-sm text-gray-500">Upload a CSV file to see your analytics dashboard</p>
            <button 
              @click="currentView = 'upload'"
              class="mt-6 btn-primary"
            >
              Upload CSV File
            </button>
          </div>
        </div>

        <!-- Other Views -->
        <div v-if="['analytics', 'reports'].includes(currentView)">
          <div class="card p-16 text-center">
            <h3 class="text-lg font-medium text-gray-900">Coming Soon</h3>
            <p class="text-sm text-gray-500 mt-2">This feature is under development</p>
          </div>
        </div>

      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import Navbar from './components/Navbar.vue'
import Sidebar from './components/Sidebar.vue'
import FileUpload from './components/FileUpload.vue'
import Dashboard from './components/Dashboard.vue'
import { analyzeFile } from './services/api'

const loading = ref(false)
const error = ref(null)
const analysisData = ref(null)
const currentView = ref('dashboard')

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
