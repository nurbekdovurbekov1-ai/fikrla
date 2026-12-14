<template>
  <div class="min-h-screen flex flex-col bg-white dark:bg-slate-950 text-slate-800 dark:text-slate-200">
    <NewsHeader />
    <main class="flex-1">
      <RouterView v-slot="{ Component }">
        <component :is="Component" :key="route.fullPath" />
      </RouterView>
    </main>
    <NewsFooter />
  </div>
</template>

<script setup>
import { useRoute } from 'vue-router'
import NewsHeader from '@/components/news/NewsHeader.vue'
import NewsFooter from '@/components/news/NewsFooter.vue'

const route = useRoute()
</script>
