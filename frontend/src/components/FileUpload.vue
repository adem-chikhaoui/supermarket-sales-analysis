<template>
  <div class="bg-white rounded-xl shadow-sm border border-gray-200 p-8">
    <div class="mb-6">
      <h3 class="text-lg font-semibold text-gray-900">Upload CSV File</h3>
      <p class="text-sm text-gray-500 mt-1">Maximum file size: 10MB</p>
    </div>
    
    <div 
      @dragover.prevent="dragover = true"
      @dragleave.prevent="dragover = false"
      @drop.prevent="handleDrop"
      :class="[
        'border-2 border-dashed rounded-lg p-12 text-center transition-all',
        dragover ? 'border-blue-500 bg-blue-50' : 'border-gray-300 hover:border-gray-400'
      ]"
    >
      <input 
        ref="fileInput"
        type="file" 
        accept=".csv"
        @change="handleFileSelect"
        class="hidden"
      />
      
      <div class="space-y-6">
        <div class="text-7xl animate-bounce">
          {{ dragover ? '🎯' : '📁' }}
        </div>
        
        <div>
          <p class="text-xl font-semibold text-gray-800">
            {{ selectedFile ? '✓ ' + selectedFile.name : '✨ Drop your CSV file here' }}
          </p>
          <p class="text-sm text-gray-500 mt-2 font-medium">or click below to browse</p>
        </div>
        
        <button
          @click="$refs.fileInput.click()"
          class="inline-flex items-center gap-2 px-8 py-4 border border-transparent text-lg font-bold rounded-xl text-white bg-gradient-to-r from-indigo-600 via-purple-600 to-pink-600 hover:from-indigo-700 hover:via-purple-700 hover:to-pink-700 focus:outline-none focus:ring-4 focus:ring-purple-300 transition-all duration-300 transform hover:scale-105 shadow-lg hover:shadow-xl"
          :disabled="loading"
        >
          <span class="text-2xl">📂</span>
          <span>Browse Files</span>
        </button>
      </div>
    </div>

    <button
      v-if="selectedFile"
      @click="uploadFile"
      :disabled="loading"
      class="mt-6 w-full inline-flex justify-center items-center gap-2 px-6 py-3 border border-transparent text-base font-medium rounded-lg text-white bg-blue-600 hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500 transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
    >
      <svg v-if="!loading" class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
      </svg>
      <svg v-else class="animate-spin h-5 w-5" fill="none" viewBox="0 0 24 24">
        <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
        <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
      </svg>
      <span v-if="!loading">Analyze Data</span>
      <span v-else">Processing...</span>
    </button>
  </div>
</template>

<script setup>
import { ref } from 'vue'

const props = defineProps({
  loading: Boolean
})

const emit = defineEmits(['file-uploaded'])

const fileInput = ref(null)
const selectedFile = ref(null)
const dragover = ref(false)

const handleFileSelect = (event) => {
  const file = event.target.files[0]
  if (file && file.name.endsWith('.csv')) {
    selectedFile.value = file
  } else {
    alert('Please select a CSV file')
  }
}

const handleDrop = (event) => {
  dragover.value = false
  const file = event.dataTransfer.files[0]
  if (file && file.name.endsWith('.csv')) {
    selectedFile.value = file
  } else {
    alert('Please drop a CSV file')
  }
}

const uploadFile = () => {
  if (selectedFile.value) {
    emit('file-uploaded', selectedFile.value)
  }
}
</script>
