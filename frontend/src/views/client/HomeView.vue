<template>
  <div class="max-w-6xl mx-auto px-4 py-6">
    <p v-if="loading" class="py-24 text-center text-slate-500">Yuklanmoqda…</p>
    <div v-else-if="!list.length" class="py-24 text-center text-slate-500">
      <p class="text-lg font-semibold">Hozircha yangiliklar yo'q</p>
      <p class="mt-2 text-sm">Namunaviy ma'lumot uchun: <code class="bg-slate-100 dark:bg-slate-800 px-2 py-1 rounded">python manage.py seed_news</code></p>
    </div>

    <template v-else>
      <!-- Bosh yangilik + yon yangiliklar -->
      <section class="grid lg:grid-cols-3 gap-6">
        <div class="lg:col-span-2"><NewsCard :a="lead" variant="lead" /></div>
        <div class="space-y-4 lg:border-l lg:pl-6 border-slate-200 dark:border-slate-800">
          <NewsCard v-for="a in side" :key="a.id" :a="a" variant="row" />
        </div>
      </section>

      <!-- So'nggi yangiliklar + Ko'p o'qilgan -->
      <section class="mt-10 grid lg:grid-cols-3 gap-8">
        <div class="lg:col-span-2">
          <h2 class="section-title">So'nggi yangiliklar</h2>
          <ul class="divide-y divide-slate-200 dark:divide-slate-800">
            <li v-for="a in latest" :key="a.id" class="py-3">
              <RouterLink :to="`/news/${a.slug}`" class="group flex gap-4">
                <span class="w-12 flex-shrink-0 text-sm font-bold text-red-600 pt-0.5">{{ fmtTime(a.published_at) }}</span>
                <span>
                  <span class="block font-semibold leading-snug group-hover:text-red-600">{{ a.title }}</span>
                  <span class="text-xs text-slate-500">{{ a.category.name }} · {{ fmtDate(a.published_at) }}</span>
                </span>
              </RouterLink>
            </li>
          </ul>
        </div>
        <aside>
          <h2 class="section-title">Ko'p o'qilgan</h2>
          <ol class="space-y-4">
            <li v-for="(a, i) in popular" :key="a.id">
              <RouterLink :to="`/news/${a.slug}`" class="group flex gap-3">
                <span class="text-3xl font-black text-slate-200 dark:text-slate-700 leading-none w-8">{{ i + 1 }}</span>
                <span>
                  <span class="block font-semibold leading-snug group-hover:text-red-600">{{ a.title }}</span>
                  <span class="text-xs text-slate-500">{{ fmtViews(a.views) }} ko'rish</span>
                </span>
              </RouterLink>
            </li>
          </ol>
        </aside>
      </section>

      <!-- Bo'limlar -->
      <section v-for="s in sections" :key="s.c.id" class="mt-10">
        <div class="flex items-baseline justify-between">
          <h2 class="section-title">{{ s.c.name }}</h2>
          <RouterLink :to="`/category/${s.c.slug}`" class="text-sm font-semibold text-red-600 hover:underline">Barchasi →</RouterLink>
        </div>
        <div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-5">
          <NewsCard v-for="a in s.items" :key="a.id" :a="a" />
        </div>
      </section>
    </template>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { newsApi } from '@/api/news'
import { fmtTime, fmtDate, fmtViews } from '@/utils/news'
import NewsCard from '@/components/news/NewsCard.vue'

const list = ref([])
const popular = ref([])
const cats = ref([])
const loading = ref(true)

onMounted(async () => {
  try {
    const [a, p, c] = await Promise.all([newsApi.articles({ limit: 40 }), newsApi.popular(6), newsApi.categories()])
    list.value = a.data; popular.value = p.data; cats.value = c.data
  } catch { /* bo'sh holat ko'rsatiladi */ } finally { loading.value = false }
})

const lead = computed(() => list.value.find((a) => a.is_featured) || list.value[0])
const rest = computed(() => list.value.filter((a) => a.id !== lead.value?.id))
const side = computed(() => rest.value.slice(0, 3))
const latest = computed(() => rest.value.slice(3, 13))
const sections = computed(() =>
  cats.value.map((c) => ({ c, items: list.value.filter((a) => a.category.id === c.id).slice(0, 4) }))
    .filter((s) => s.items.length).slice(0, 3)
)
</script>

<style scoped>
.section-title { @apply text-lg font-extrabold uppercase tracking-wide mb-4 pb-2 border-b-2 border-red-600 inline-block; }
</style>
