<template>
  <div class="bg-white dark:bg-gray-800/50 rounded-2xl p-6 shadow-sm flex flex-col justify-between">
    <div>
      <div class="flex items-center text-gray-500 dark:text-gray-400">
        <component :is="icon" class="w-5 h-5 mr-2" />
        <span class="text-sm font-medium">{{ title }}</span>
      </div>
      <p class="text-4xl font-bold text-gray-900 dark:text-white mt-3">{{ value }}</p>
    </div>
  </div>
</template>

<script setup>
defineProps({
  title: String,
  value: String,
  icon: Object,
});
</script>