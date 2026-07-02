<template>
  <div class="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
    <div class="flex items-center justify-between mb-2">
      <p class="text-sm font-medium text-gray-500">{{ title }}</p>
      <span class="text-2xl">{{ icon }}</span>
    </div>
    <p class="text-3xl font-bold text-gray-900">{{ value }}</p>
    <div class="mt-4 flex items-center">
      <div :class="['w-full h-1 rounded-full', bgColor]"></div>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  title: String,
  value: [String, Number],
  icon: String,
  color: {
    type: String,
    default: 'blue'
  }
})

const bgColor = computed(() => {
  const colors = {
    green: 'bg-green-500',
    blue: 'bg-blue-500',
    yellow: 'bg-yellow-500',
    red: 'bg-red-500'
  }
  return colors[props.color] || colors.blue
})
</script>
