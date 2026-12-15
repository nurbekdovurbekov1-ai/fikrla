<template>
  <header class="sticky top-0 z-40 bg-white dark:bg-slate-900 border-b border-slate-200 dark:border-slate-800">
    <div class="bg-slate-900 text-slate-300 text-xs">
      <div class="max-w-6xl mx-auto px-4 h-8 flex items-center justify-between">
        <span>{{ today() }}</span>
        <span>Toshkent · O'zbekcha</span>
      </div>
    </div>
    <div class="max-w-6xl mx-auto px-4 h-16 flex items-center gap-4">
      <RouterLink to="/" class="flex items-center gap-2 text-2xl font-black tracking-tight text-slate-900 dark:text-white">
        <img v-if="site.logo" :src="site.logo" :alt="site.site_title || 'Fikrla.uz'" class="h-10 w-10 object-contain rounded-sm" />
        <span>Fikrla<span class="text-red-600">.uz</span></span>
      </RouterLink>
      <form class="ml-auto flex w-full max-w-xs" @submit.prevent="search">
        <input v-model="q" type="search" placeholder="Yangiliklarni qidirish…"
          class="flex-1 min-w-0 px-3 py-2 text-sm rounded-l-md border border-slate-300 dark:border-slate-700 bg-white dark:bg-slate-800 focus:outline-none focus:border-red-600" />
        <button class="px-3 rounded-r-md bg-red-600 text-white text-sm font-semibold hover:bg-red-700">Izlash</button>
      </form>
    </div>
    <nav class="border-t border-slate-100 dark:border-slate-800">
      <div class="max-w-6xl mx-auto px-4 flex gap-1 overflow-x-auto text-sm font-semibold whitespace-nowrap">
        <RouterLink to="/" exact-active-class="!text-red-600 border-red-600" class="px-3 py-2.5 border-b-2 border-transparent hover:text-red-600">Bosh sahifa</RouterLink>
        <RouterLink v-for="c in cats" :key="c.id" :to="`/category/${c.slug}`" active-class="!text-red-600 border-red-600"
          class="px-3 py-2.5 border-b-2 border-transparent hover:text-red-600">{{ c.name }}</RouterLink>
      </div>
    </nav>
  </header>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { newsApi } from '@/api/news'
import { today } from '@/utils/news'

const router = useRouter()
const cats = ref([])
const q = ref('')
const site = ref({ logo: '', site_title: 'Fikrla.uz' })

onMounted(async () => {
  try { cats.value = (await newsApi.categories()).data } catch { /* tarmoq xatosi - menyu bo'sh qoladi */ }
  try { site.value = (await newsApi.settings()).data || site.value } catch { /* logo sozlamasi yo'q bo'lishi mumkin */ }
})

function search() {
  if (q.value.trim()) router.push({ path: '/search', query: { q: q.value.trim() } })
}
</script>
