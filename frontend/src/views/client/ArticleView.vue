<template>
  <div class="max-w-6xl mx-auto px-4 py-6">
    <p v-if="loading" class="py-24 text-center text-slate-500">Yuklanmoqda…</p>
    <div v-else-if="!article" class="py-24 text-center">
      <p class="text-lg font-semibold">Maqola topilmadi</p>
      <RouterLink to="/" class="mt-3 inline-block text-red-600 font-semibold hover:underline">← Bosh sahifaga qaytish</RouterLink>
    </div>

    <div v-else class="grid lg:grid-cols-3 gap-10">
      <article class="lg:col-span-2">
        <RouterLink :to="`/category/${article.category.slug}`" class="text-xs font-bold uppercase tracking-wide bg-red-600 text-white px-2 py-0.5 rounded">{{ article.category.name }}</RouterLink>
        <h1 class="mt-3 text-3xl md:text-4xl font-extrabold leading-tight">{{ article.title }}</h1>
        <p class="mt-3 text-sm text-slate-500">
          {{ fmtDate(article.published_at) }} · {{ fmtTime(article.published_at) }}
          <span v-if="article.author"> · {{ article.author }}</span> · {{ fmtViews(article.views) }} ko'rish
        </p>

        <img v-if="article.image" :src="article.image" :alt="article.title" class="mt-5 w-full rounded-lg" />
        <div v-else class="mt-5 aspect-[16/9] rounded-lg bg-gradient-to-br" :class="coverClass(article)" />

        <p v-if="article.summary" class="mt-6 text-lg font-semibold text-slate-700 dark:text-slate-300">{{ article.summary }}</p>
        <div class="mt-4 space-y-4 text-[17px] leading-relaxed">
          <p v-for="(p, i) in paragraphs" :key="i">{{ p }}</p>
        </div>

        <div class="mt-8 pt-4 border-t border-slate-200 dark:border-slate-800 flex flex-wrap items-center gap-2 text-sm">
          <span class="font-semibold mr-1">Ulashish:</span>
          <a :href="`https://t.me/share/url?url=${shareUrl}&text=${encodeURIComponent(article.title)}`" target="_blank" rel="noopener" class="px-3 py-1.5 rounded bg-sky-500 text-white hover:bg-sky-600">Telegram</a>
          <a :href="`https://www.facebook.com/sharer/sharer.php?u=${shareUrl}`" target="_blank" rel="noopener" class="px-3 py-1.5 rounded bg-blue-600 text-white hover:bg-blue-700">Facebook</a>
          <button class="px-3 py-1.5 rounded bg-slate-200 dark:bg-slate-800 hover:bg-slate-300 dark:hover:bg-slate-700" @click="copy">{{ copied ? 'Nusxalandi ✓' : 'Havolani nusxalash' }}</button>
        </div>
      </article>

      <aside v-if="related.length">
        <h2 class="text-lg font-extrabold uppercase tracking-wide mb-4 pb-2 border-b-2 border-red-600 inline-block">O'xshash yangiliklar</h2>
        <div class="space-y-4"><NewsCard v-for="a in related" :key="a.id" :a="a" variant="row" /></div>
      </aside>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { newsApi } from '@/api/news'
import { fmtDate, fmtTime, fmtViews, coverClass } from '@/utils/news'
import NewsCard from '@/components/news/NewsCard.vue'

const route = useRoute()
const article = ref(null)
const related = ref([])
const loading = ref(true)
const copied = ref(false)

const paragraphs = computed(() => (article.value?.body || '').split(/\n\s*\n/).filter(Boolean))
const shareUrl = computed(() => encodeURIComponent(window.location.href))

onMounted(async () => {
  try {
    article.value = (await newsApi.article(route.params.slug)).data
    document.title = `${article.value.title} — Fikirla.uz`
    related.value = (await newsApi.articles({ category: article.value.category.slug, exclude: article.value.slug, limit: 4 })).data
  } catch { /* maqola topilmadi */ } finally { loading.value = false }
})

async function copy() {
  try { await navigator.clipboard.writeText(window.location.href); copied.value = true; setTimeout(() => (copied.value = false), 2000) } catch { /* clipboard mavjud emas */ }
}
</script>
