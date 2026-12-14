<template>
  <div class="space-y-5">
    <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
      <div>
        <h1 class="text-xl sm:text-2xl font-bold text-white tracking-tight">Maqolalar</h1>
        <p class="text-slate-400 text-xs sm:text-sm mt-0.5">Barcha maqolarni boshqarish</p>
      </div>
      <router-link
        to="/admin/articles/new"
        class="inline-flex items-center gap-1.5 text-xs sm:text-sm font-medium bg-brand-600 hover:bg-brand-500 text-white px-3.5 py-1.5 rounded-xl shadow-sm transition-colors"
      >
        <Plus class="w-4 h-4" />
        <span>Yangi maqola</span>
      </router-link>
    </div>

    <div class="bg-slate-800/80 rounded-2xl p-4 sm:p-6 border border-slate-700/70 backdrop-blur-sm shadow-sm">
      <div class="overflow-x-auto w-full rounded-xl">
        <table class="w-full text-sm text-left min-w-[600px]">
          <thead class="bg-slate-900/60 border-b border-slate-700/70">
            <tr>
              <th class="py-2.5 px-3 text-slate-400 font-medium text-xs uppercase tracking-wider whitespace-nowrap">Sarlavha</th>
              <th class="py-2.5 px-3 text-slate-400 font-medium text-xs uppercase tracking-wider whitespace-nowrap">Kategoriya</th>
              <th class="py-2.5 px-3 text-slate-400 font-medium text-xs uppercase tracking-wider whitespace-nowrap">Muallif</th>
              <th class="py-2.5 px-3 text-slate-400 font-medium text-xs uppercase tracking-wider whitespace-nowrap">Ko'rishlar</th>
              <th class="py-2.5 px-3 text-slate-400 font-medium text-xs uppercase tracking-wider whitespace-nowrap">Holat</th>
              <th class="py-2.5 px-3 text-slate-400 font-medium text-xs uppercase tracking-wider whitespace-nowrap">Sana</th>
            </tr>
          </thead>
          <tbody class="divide-y divide-slate-700/60">
            <tr v-for="article in articles" :key="article.id" class="hover:bg-slate-700/30 transition-colors">
              <td class="py-3 px-3 font-medium text-brand-400 whitespace-nowrap max-w-[250px] truncate">{{ article.title }}</td>
              <td class="py-3 px-3 text-slate-300">{{ article.category?.name }}</td>
              <td class="py-3 px-3 text-slate-300">{{ article.author || '-' }}</td>
              <td class="py-3 px-3 text-white font-medium">{{ article.views }}</td>
              <td class="py-3 px-3 whitespace-nowrap">
                <span class="badge text-[10px] font-medium inline-flex items-center gap-1.5" :class="article.is_published ? 'badge-green' : 'badge-amber'">
                  <span class="w-1.5 h-1.5 rounded-full" :class="article.is_published ? 'bg-emerald-400' : 'bg-amber-400'" />
                  {{ article.is_published ? 'E\'lon qilingan' : 'Qoralama' }}
                </span>
              </td>
              <td class="py-3 px-3 text-slate-400 text-xs whitespace-nowrap">{{ formatDate(article.published_at) }}</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { Plus } from '@lucide/vue'
import { adminApi } from '@/api/admin'

const articles = ref([])

function formatDate(d) {
  return new Date(d).toLocaleDateString('uz-UZ', { day: '2-digit', month: 'short', year: 'numeric' })
}

onMounted(async () => {
  try {
    const res = await adminApi.getArticles({ limit: 50 })
    articles.value = res.data
  } catch (e) {
    console.error('Maqolalarni yuklab bo\'lmadi:', e)
  }
})
</script>
