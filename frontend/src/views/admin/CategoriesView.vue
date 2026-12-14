<template>
  <div class="space-y-5">
    <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
      <div>
        <h1 class="text-xl sm:text-2xl font-bold text-white tracking-tight">Kategoriyalar</h1>
        <p class="text-slate-400 text-xs sm:text-sm mt-0.5">Yangilik bo'limlarini boshqarish</p>
      </div>
    </div>

    <div class="bg-slate-800/80 rounded-2xl p-4 sm:p-6 border border-slate-700/70 backdrop-blur-sm shadow-sm">
      <div class="overflow-x-auto w-full rounded-xl">
        <table class="w-full text-sm text-left min-w-[400px]">
          <thead class="bg-slate-900/60 border-b border-slate-700/70">
            <tr>
              <th class="py-2.5 px-3 text-slate-400 font-medium text-xs uppercase tracking-wider whitespace-nowrap">Nomi</th>
              <th class="py-2.5 px-3 text-slate-400 font-medium text-xs uppercase tracking-wider whitespace-nowrap">Slug</th>
              <th class="py-2.5 px-3 text-slate-400 font-medium text-xs uppercase tracking-wider whitespace-nowrap">Tartib</th>
              <th class="py-2.5 px-3 text-slate-400 font-medium text-xs uppercase tracking-wider whitespace-nowrap">Maqolalar soni</th>
            </tr>
          </thead>
          <tbody class="divide-y divide-slate-700/60">
            <tr v-for="category in categories" :key="category.id" class="hover:bg-slate-700/30 transition-colors">
              <td class="py-3 px-3 font-medium text-brand-400 whitespace-nowrap">{{ category.name }}</td>
              <td class="py-3 px-3 text-slate-300">{{ category.slug }}</td>
              <td class="py-3 px-3 text-white font-medium">{{ category.order }}</td>
              <td class="py-3 px-3 text-white font-medium">{{ category.article_count || 0 }}</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { adminApi } from '@/api/admin'

const categories = ref([])

onMounted(async () => {
  try {
    const res = await adminApi.getCategories()
    categories.value = res.data
  } catch (e) {
    console.error('Kategoriyalarni yuklab bo\'lmadi:', e)
  }
})
</script>
