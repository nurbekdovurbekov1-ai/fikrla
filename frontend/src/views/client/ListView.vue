<template>
  <div class="max-w-6xl mx-auto px-4 py-6">
    <h1 class="text-2xl md:text-3xl font-extrabold pb-2 mb-6 border-b-2 border-red-600 inline-block">{{ title }}</h1>
    <p v-if="loading" class="py-16 text-center text-slate-500">Yuklanmoqda…</p>
    <p v-else-if="!items.length" class="py-16 text-center text-slate-500">Hech narsa topilmadi.</p>
    <div v-else class="grid sm:grid-cols-2 lg:grid-cols-3 gap-6">
      <NewsCard v-for="a in items" :key="a.id" :a="a" />
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { newsApi } from '@/api/news'
import NewsCard from '@/components/news/NewsCard.vue'

const route = useRoute()
const items = ref([])
const cats = ref([])
const loading = ref(true)

const q = computed(() => route.query.q || '')
const title = computed(() => {
  if (route.name === 'search') return `“${q.value}” bo'yicha qidiruv`
  return cats.value.find((c) => c.slug === route.params.slug)?.name || 'Yangiliklar'
})

onMounted(async () => {
  try {
    const params = route.name === 'search' ? { q: q.value, limit: 60 } : { category: route.params.slug, limit: 60 }
    const [a, c] = await Promise.all([newsApi.articles(params), newsApi.categories()])
    items.value = a.data; cats.value = c.data
  } catch { /* bo'sh holat */ } finally { loading.value = false }
})
</script>
