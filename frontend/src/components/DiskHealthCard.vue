<template>
  <div class="bg-white dark:bg-gray-800/50 rounded-2xl p-5 shadow-sm">
    <h3 class="font-semibold text-gray-800 dark:text-gray-100 mb-4">磁盘健康状态</h3>
    <ul class="space-y-3">
      <li v-for="disk in disks" :key="disk.name" class="flex items-center justify-between text-sm">
        <div class="flex items-center">
          <HardDrive class="w-4 h-4 mr-2 text-gray-400" />
          <span class="text-gray-700 dark:text-gray-300">{{ disk.model }}</span>
        </div>
        <div class="flex items-center">
          <span class="w-2 h-2 rounded-full bg-green-500 mr-2"></span>
          <span class="font-medium text-gray-600 dark:text-gray-400">{{ disk.health_status }}</span>
        </div>
      </li>
    </ul>
  </div>
</template>

<script setup>
import { HardDrive } from 'lucide-vue-next';
defineProps({
  disks: Array,
});
</script>