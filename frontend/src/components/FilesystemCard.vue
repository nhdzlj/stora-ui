<template>
  <div class="bg-white dark:bg-gray-800/50 rounded-2xl p-5 shadow-sm">
    <div class="flex justify-between items-center mb-3">
      <div>
        <h3 class="font-semibold text-gray-800 dark:text-gray-100">{{ mountpoint }}</h3>
        <p class="text-xs text-gray-500 dark:text-gray-400">{{ filesystem }}</p>
      </div>
      <span class="font-bold text-lg text-blue-500">{{ usagePercentage }}%</span>
    </div>
    <div class="w-full bg-gray-200 dark:bg-gray-700 rounded-full h-2">
      <div class="bg-blue-500 h-2 rounded-full" :style="{ width: usagePercentage + '%' }"></div>
    </div>
    <div class="text-right text-xs text-gray-500 dark:text-gray-400 mt-2">
      已用 {{ usedSpace }} / 共 {{ totalSpace }}
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue';

const props = defineProps({
  filesystem: String,
  mountpoint: String,
  size_bytes: Number,
  used_bytes: Number,
});

const formatBytes = (bytes) => {
  if (!bytes || bytes === 0) return '0 B';
  const k = 1024;
  const sizes = ['B', 'KB', 'MB', 'GB', 'TB', 'PB'];
  const i = Math.floor(Math.log(bytes) / Math.log(k));
  return parseFloat((bytes / Math.pow(k, i)).toFixed(1)) + ' ' + sizes[i];
};

const usagePercentage = computed(() =>
  props.size_bytes > 0 ? Math.round((props.used_bytes / props.size_bytes) * 100) : 0
);
const usedSpace = computed(() => formatBytes(props.used_bytes));
const totalSpace = computed(() => formatBytes(props.size_bytes));
</script>