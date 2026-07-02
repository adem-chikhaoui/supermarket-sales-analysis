<template>
  <div class="card p-6">
    <h3 class="text-base font-semibold text-gray-900 mb-4">{{ title }}</h3>
    <div class="h-80">
      <slot></slot>
    </div>
  </div>
</template>

<script setup>
defineProps({
  title: String
})
</script>
