<template>
  <nav class="h-16 bg-white border-b border-gray-200 fixed top-0 left-0 right-0 z-30">
    <div class="h-full px-6 flex items-center justify-between">
      <!-- Left: Logo & Brand -->
      <div class="flex items-center gap-8">
        <div class="flex items-center gap-3">
          <div class="w-9 h-9 bg-indigo-600 rounded-lg flex items-center justify-center">
            <svg class="w-5 h-5 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z" />
            </svg>
          </div>
          <span class="text-lg font-semibold text-gray-900">Sales Analyzer</span>
        </div>
      </div>

      <!-- Center: Search (disabled for MVP) -->
      <div class="hidden md:flex flex-1 max-w-md mx-8">
        <div class="w-full relative">
          <input 
            type="text" 
            placeholder="Search..." 
            disabled
            class="w-full pl-10 pr-4 py-2 border border-gray-200 rounded-lg text-sm bg-gray-50 text-gray-400 cursor-not-allowed"
          >
          <svg class="w-5 h-5 text-gray-400 absolute left-3 top-2.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
          </svg>
        </div>
      </div>

      <!-- Right: User Avatar only -->
      <div class="flex items-center gap-4">
        <div class="w-9 h-9 bg-gradient-to-br from-indigo-500 to-indigo-600 rounded-full flex items-center justify-center text-white font-semibold text-sm">
          JD
        </div>
      </div>
    </div>
  </nav>
</template>

<script setup>
// No props or emits needed
</script>
