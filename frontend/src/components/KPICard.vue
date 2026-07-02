<template>
  <div class="card p-6 hover:shadow-soft transition-shadow">
    <div class="flex items-start justify-between">
      <div class="flex-1">
        <p class="text-sm font-medium text-gray-500 mb-1">{{ title }}</p>
        <p class="text-3xl font-semibold text-gray-900">{{ value }}</p>
        <div v-if="change" class="flex items-center gap-1 mt-2">
          <svg 
            v-if="change > 0" 
            class="w-4 h-4 text-green-500" 
            fill="currentColor" 
            viewBox="0 0 20 20"
          >
            <path fill-rule="evenodd" d="M5.293 9.707a1 1 0 010-1.414l4-4a1 1 0 011.414 0l4 4a1 1 0 01-1.414 1.414L11 7.414V15a1 1 0 11-2 0V7.414L6.707 9.707a1 1 0 01-1.414 0z" clip-rule="evenodd" />
          </svg>
          <span :class="[
            'text-sm font-medium',
            change > 0 ? 'text-green-600' : 'text-red-600'
          ]">
            {{ Math.abs(change) }}%
          </span>
          <span class="text-sm text-gray-500">vs last month</span>
        </div>
      </div>
      <div :class="['w-12 h-12 rounded-lg flex items-center justify-center', iconBg]">
        <span class="text-2xl">{{ icon }}</span>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  title: String,
  value: [String, Number],
  icon: String,
  change: Number,
  color: {
    type: String,
    default: 'blue'
  }
})

const iconBg = computed(() => {
  const colors = {
    blue: 'bg-blue-50',
    green: 'bg-green-50',
    yellow: 'bg-yellow-50',
    purple: 'bg-purple-50'
  }
  return colors[props.color] || colors.blue
})
</script>
