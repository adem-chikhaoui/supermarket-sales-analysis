<template>
  <div class="card p-8">
    <div 
      @dragover.prevent="dragover = true"
      @dragleave.prevent="dragover = false"
      @drop.prevent="handleDrop"
      :class="[
        'border-2 border-dashed rounded-lg p-12 text-center transition-all',
        dragover ? 'border-indigo-500 bg-indigo-50' : 'border-gray-300 hover:border-gray-400'
      ]"
    >
      <input 
        ref="fileInput"
        type="file" 
        accept=".csv"
        @change="handleFileSelect"
        class="hidden"
      />
      
      <div class="space-y-4">
        <svg class="mx-auto h-16 w-16 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 16a4 4 0 01-.88-7.903A5 5 0 1115.9 6L16 6a5 5 0 011 9.9M15 13l-3-3m0 0l-3 3m3-3v12" />
        </svg>
        
        <div>
          <p class="text-base font-medium text-gray-900">
            {{ selectedFile ? selectedFile.name : 'Drop your CSV file here' }}
          </p>
          <p class="text-sm text-gray-500 mt-1">or click below to browse</p>
        </div>
        
        <button
          @click="$refs.fileInput.click()"
          class="inline-flex items-center gap-2 px-4 py-2 border border-gray-300 text-sm font-medium rounded-lg text-gray-700 bg-white hover:bg-gray-50 transition-colors"
          :disabled="loading"
        >
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-8l-4-4m0 0L8 8m4-4v12" />
          </svg>
          Browse Files
        </button>
      </div>
    </div>

    <button
      v-if="selectedFile"
      @click="uploadFile"
      :disabled="loading"
      class="mt-6 w-full btn-primary"
    >
      <svg v-if="!loading" class="w-5 h-5 inline-block mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
      </svg>
      <svg v-else class="animate-spin h-5 w-5 inline-block mr-2" fill="none" viewBox="0 0 24 24">
        <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
        <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
      </svg>
      <span v-if="!loading">Analyze Data</span>
      <span v-else>Processing...</span>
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
