<template>
  <div class="max-w-7xl mx-auto">
    <header class="mb-8">
      <h1 class="text-4xl font-bold text-gray-900 dark:text-white">存储概览</h1>
      <p class="text-gray-500 dark:text-gray-400 mt-1">系统存储空间使用情况与磁盘健康状态。</p>
    </header>

    <div v-if="loading" class="text-center text-gray-500">正在加载数据...</div>
    <div v-if="error" class="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded-lg relative" role="alert">
      <strong class="font-bold">加载失败!</strong>
      <span class="block sm:inline">{{ error }}</span>
    </div>

    <div v-if="data" class="grid grid-cols-1 lg:grid-cols-3 gap-6">
      <!-- Left Column / Top on Mobile -->
      <div class="lg:col-span-1 space-y-6">
        <InfoCard title="总容量" :value="formatBytes(data.total_bytes)" :icon="Database" />
        <InfoCard title="已用空间" :value="formatBytes(data.used_bytes)" :icon="PieChart" />
        <InfoCard title="可用空间" :value="formatBytes(data.total_bytes - data.used_bytes)" :icon="Container" />
      </div>
      
      <!-- Right Column / Bottom on Mobile -->
      <div class="lg:col-span-2 space-y-6">
        <DiskHealthCard :disks="data.physical_disks" />
        <div class="bg-white dark:bg-gray-800/50 rounded-2xl p-5 shadow-sm">
          <h3 class="font-semibold text-gray-800 dark:text-gray-100 mb-4">文件系统使用率</h3>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
            <FilesystemCard
              v-for="fs in data.filesystems"
              :key="fs.filesystem"
              :filesystem="fs.filesystem"
              :mountpoint="fs.mountpoint"
              :size_bytes="fs.size_bytes"
              :used_bytes="fs.used_bytes"
            />
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import axios from 'axios';
import { Database, PieChart, Container } from 'lucide-vue-next';

import InfoCard from './InfoCard.vue';
import DiskHealthCard from './DiskHealthCard.vue';
import FilesystemCard from './FilesystemCard.vue';

const data = ref(null);
const loading = ref(true);
const error = ref(null);

// API 客户端配置
const apiClient = axios.create({
  baseURL: 'http://127.0.0.1:5000/api',
  headers: {
    'Content-Type': 'application/json',
  },
});

const fetchData = async () => {
  try {
    const response = await apiClient.get('/storage/overview');
    data.value = response.data;
  } catch (err) {
    error.value = '无法连接到后端服务。请确保后端正在运行。';
    console.error(err);
  } finally {
    loading.value = false;
  }
};

const formatBytes = (bytes) => {
  if (!bytes || bytes === 0) return '0 B';
  const k = 1024;
  const sizes = ['B', 'KB', 'MB', 'GB', 'TB', 'PB'];
  const i = Math.floor(Math.log(bytes) / Math.log(k));
  return parseFloat((bytes / Math.pow(k, i)).toFixed(1)) + ' ' + sizes[i];
};

onMounted(() => {
  fetchData();
});
</script>