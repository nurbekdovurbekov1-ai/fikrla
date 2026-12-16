<template>
  <div class="space-y-5 max-w-full overflow-hidden">
    <!-- Page Title -->
    <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
      <div>
        <h1 class="text-xl sm:text-2xl font-bold text-white tracking-tight">Dashboard</h1>
        <p class="text-slate-400 text-xs sm:text-sm mt-0.5">Fikirla.uz statistikasi va ko'rsatkichlari</p>
      </div>
      <div class="flex items-center gap-2.5 self-start sm:self-auto flex-wrap">
        <div class="flex items-center gap-1.5 text-xs sm:text-sm text-slate-400 bg-slate-800/80 px-3 py-1.5 rounded-xl border border-slate-700/60">
          <Clock class="w-3.5 h-3.5 text-brand-400" />
          <span>{{ todayLabel }}</span>
        </div>
      </div>
    </div>

    <!-- Error alert -->
    <div v-if="error" class="bg-red-950/40 border border-red-500/30 rounded-2xl p-4 flex items-start gap-3">
      <AlertTriangle class="w-5 h-5 text-red-400 flex-shrink-0 mt-0.5" />
      <div class="flex-1 min-w-0">
        <p class="text-red-300 font-semibold text-sm">Ma'lumotlarni yuklab bo'lmadi</p>
        <p class="text-red-400 text-xs mt-1">{{ error }}</p>
      </div>
      <button @click="loadDashboard" class="btn-sm btn-outline text-red-300 border-red-500/40 hover:bg-red-500/10 text-xs">
        Qayta yuklash
      </button>
    </div>

    <!-- KPI Cards -->
    <div v-if="loading" class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 sm:gap-4">
      <div v-for="i in 4" :key="i" class="skeleton h-28 rounded-2xl bg-slate-800" />
    </div>

    <div v-else class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 sm:gap-4">
      <div
        v-for="card in kpiCards"
        :key="card.label"
        class="group relative overflow-hidden rounded-2xl border border-slate-700/60 bg-gradient-to-br p-4 sm:p-5 transition-all duration-300 hover:-translate-y-0.5 hover:border-slate-500 shadow-sm"
        :class="card.cardBg"
      >
        <div class="absolute -top-6 -right-6 w-20 h-20 rounded-full opacity-20 blur-2xl" :class="card.glow" />
        <div class="flex items-start justify-between mb-3 relative">
          <p class="text-slate-300 text-xs sm:text-sm font-medium">{{ card.label }}</p>
          <div class="w-9 h-9 rounded-xl flex items-center justify-center backdrop-blur-sm flex-shrink-0" :class="card.iconBg">
            <component :is="card.icon" class="w-4.5 h-4.5" :class="card.iconColor" />
          </div>
        </div>
        <p class="text-2xl sm:text-[26px] font-bold text-white leading-tight relative truncate">{{ card.value }}</p>
        <div class="mt-2.5 flex items-center gap-1.5 text-[11px] sm:text-xs relative flex-wrap">
          <span :class="card.change >= 0 ? 'text-emerald-400' : 'text-red-400'" class="font-semibold whitespace-nowrap">
            {{ card.change >= 0 ? '▲' : '▼' }} {{ Math.abs(card.change) }}%
          </span>
          <span class="text-slate-400 truncate">o'tgan oyga nisbatan</span>
        </div>
      </div>
    </div>

    <!-- Charts Row -->
    <div class="grid grid-cols-1 lg:grid-cols-3 gap-4 sm:gap-6">
      <!-- Articles Chart -->
      <div class="lg:col-span-2 bg-slate-800/80 rounded-2xl p-4 sm:p-6 border border-slate-700/70 backdrop-blur-sm shadow-sm">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 mb-5">
          <div>
            <h2 class="font-bold text-white text-base sm:text-lg">Maqolalar Dinamikasi</h2>
            <p class="text-slate-400 text-xs mt-0.5">Qo'shilgan maqolalar bo'yicha statistika</p>
          </div>
          <div class="flex gap-1 bg-slate-900/80 rounded-xl p-1 border border-slate-700/60 self-start sm:self-auto">
            <button
              v-for="opt in chartPeriods"
              :key="opt.value"
              @click="chartPeriod = opt.value"
              class="px-2.5 py-1 sm:px-3 sm:py-1.5 rounded-lg text-xs font-medium transition-colors"
              :class="chartPeriod === opt.value
                ? 'bg-brand-500/20 text-brand-300 border border-brand-500/40'
                : 'text-slate-400 hover:text-slate-200 border border-transparent'"
            >
              {{ opt.label }}
            </button>
          </div>
        </div>
        <div class="h-60 sm:h-64 relative w-full overflow-hidden">
          <div v-if="chartEmpty" class="absolute inset-0 flex flex-col items-center justify-center text-slate-500">
            <BarChart3 class="w-8 h-8 mb-2 opacity-40" />
            <p class="text-xs sm:text-sm">Hali maqola ma'lumotlari yo'q</p>
          </div>
          <canvas v-show="!chartEmpty" ref="articlesChartRef" class="w-full h-full" />
        </div>
      </div>

      <!-- Category Breakdown -->
      <div class="bg-slate-800/80 rounded-2xl p-4 sm:p-6 border border-slate-700/70 backdrop-blur-sm shadow-sm">
        <h2 class="font-bold text-white text-base sm:text-lg mb-5">Kategoriyalar</h2>
        <div class="space-y-3.5">
          <div
            v-for="item in categoryData"
            :key="item.label"
            class="flex items-center gap-3 group cursor-pointer"
            @click="filterByCategory(item.slug)"
          >
            <div class="w-2.5 h-2.5 rounded-full flex-shrink-0 transition-transform group-hover:scale-125" :style="{ backgroundColor: item.color, boxShadow: `0 0 12px ${item.color}66` }" />
            <div class="flex-1 min-w-0">
              <div class="flex justify-between text-xs sm:text-sm mb-1">
                <span class="text-slate-300 truncate">{{ item.label }}</span>
                <span class="font-bold text-white ml-2">{{ item.count }}</span>
              </div>
              <div class="h-1.5 bg-slate-700/70 rounded-full overflow-hidden">
                <div
                  class="h-full rounded-full transition-all duration-1000"
                  :style="{ width: item.pct + '%', backgroundColor: item.color }"
                />
              </div>
            </div>
            <span class="text-[11px] sm:text-xs text-slate-400 w-8 text-right font-medium">{{ item.pct }}%</span>
          </div>
        </div>

        <div class="mt-5 pt-5 border-t border-slate-700/70">
          <div class="grid grid-cols-3 gap-2 text-center">
            <div class="bg-slate-900/40 p-2.5 rounded-xl border border-slate-700/40">
              <p class="text-slate-400 text-[10px] sm:text-xs truncate">Jami</p>
              <p class="text-base sm:text-lg font-bold text-white mt-0.5">{{ totalArticles }}</p>
            </div>
            <div class="bg-slate-900/40 p-2.5 rounded-xl border border-slate-700/40">
              <p class="text-slate-400 text-[10px] sm:text-xs truncate">Bugun</p>
              <p class="text-base sm:text-lg font-bold text-brand-400 mt-0.5">{{ todayArticles }}</p>
            </div>
            <div class="bg-slate-900/40 p-2.5 rounded-xl border border-slate-700/40">
              <p class="text-slate-400 text-[10px] sm:text-xs truncate">Ko'rishlar</p>
              <p class="text-base sm:text-lg font-bold text-emerald-400 mt-0.5">{{ totalViews }}</p>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Latest Articles + Popular Articles -->
    <div class="grid grid-cols-1 lg:grid-cols-3 gap-4 sm:gap-6">
      <!-- Latest Articles -->
      <div class="lg:col-span-2 bg-slate-800/80 rounded-2xl p-4 sm:p-6 border border-slate-700/70 backdrop-blur-sm shadow-sm">
        <div class="flex items-center justify-between mb-4 sm:mb-5">
          <div>
            <h2 class="font-bold text-white text-base sm:text-lg">So'nggi Maqolalar</h2>
            <p class="text-slate-400 text-xs mt-0.5">Oxirgi 10 ta maqola</p>
          </div>
          <router-link to="/admin/articles" class="flex items-center gap-1 text-brand-400 text-xs sm:text-sm font-medium hover:text-brand-300 transition-colors">
            Barchasi <ChevronRight class="w-4 h-4" />
          </router-link>
        </div>

        <div v-if="loadingArticles" class="space-y-3">
          <div v-for="i in 4" :key="i" class="skeleton h-12 rounded-xl bg-slate-700" />
        </div>

        <div v-else-if="latestArticles.length === 0" class="py-10 text-center text-slate-500">
          <FileText class="w-8 h-8 mx-auto mb-3 opacity-40" />
          <p class="text-sm">Hali maqolalar yo'q</p>
        </div>

        <div v-else class="overflow-x-auto w-full rounded-xl">
          <table class="w-full text-sm text-left min-w-[560px]">
            <thead class="bg-slate-900/60 border-b border-slate-700/70">
              <tr>
                <th class="py-2.5 px-3 text-slate-400 font-medium text-xs uppercase tracking-wider whitespace-nowrap">Sarlavha</th>
                <th class="py-2.5 px-3 text-slate-400 font-medium text-xs uppercase tracking-wider whitespace-nowrap">Kategoriya</th>
                <th class="py-2.5 px-3 text-slate-400 font-medium text-xs uppercase tracking-wider whitespace-nowrap">Ko'rishlar</th>
                <th class="py-2.5 px-3 text-slate-400 font-medium text-xs uppercase tracking-wider whitespace-nowrap">Holat</th>
                <th class="py-2.5 px-3 text-slate-400 font-medium text-xs uppercase tracking-wider whitespace-nowrap">Sana</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-slate-700/60">
              <tr v-for="article in latestArticles" :key="article.id" class="hover:bg-slate-700/30 transition-colors group">
                <td class="py-3 px-3 font-medium text-brand-400 whitespace-nowrap max-w-[200px] truncate">{{ article.title }}</td>
                <td class="py-3 px-3 text-slate-300">
                  <span class="truncate block max-w-[130px]">{{ article.category?.name }}</span>
                </td>
                <td class="py-3 px-3 text-white font-medium whitespace-nowrap">{{ article.views }}</td>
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

      <!-- Popular Articles -->
      <div class="bg-slate-800/80 rounded-2xl p-4 sm:p-6 border border-slate-700/70 backdrop-blur-sm shadow-sm">
        <h2 class="font-bold text-white text-base sm:text-lg mb-4 sm:mb-5">Ko'p O'qilgan</h2>
        <div v-if="!popularArticles.length" class="py-10 text-center text-slate-500">
          <FileText class="w-8 h-8 mx-auto mb-3 opacity-40" />
          <p class="text-sm">Hali maqolalar yo'q</p>
        </div>
        <div v-else class="space-y-3">
          <div
            v-for="(article, index) in popularArticles"
            :key="article.id"
            class="flex items-center gap-3 p-2.5 sm:p-3 rounded-xl border border-slate-700/50 bg-slate-900/30 hover:border-slate-600 transition-colors"
          >
            <div class="w-7 h-7 sm:w-8 sm:h-8 rounded-lg flex items-center justify-center text-xs sm:text-sm font-bold flex-shrink-0"
              :class="['bg-brand-500/20 text-brand-300', 'bg-purple-500/20 text-purple-300', 'bg-amber-500/20 text-amber-300'][index % 3]">
              {{ index + 1 }}
            </div>
            <div class="flex-1 min-w-0">
              <p class="text-xs sm:text-sm font-medium text-white truncate">{{ article.title }}</p>
              <p class="text-[11px] text-slate-400 truncate">{{ article.views }} ko'rish</p>
            </div>
          </div>
        </div>

        <div class="mt-5 pt-5 border-t border-slate-700/70">
          <div class="flex items-center justify-between">
            <div>
              <p class="text-slate-400 text-xs">Jami kategoriyalar</p>
              <p class="text-base sm:text-lg font-bold text-white mt-0.5">{{ totalCategories }}</p>
            </div>
            <div class="text-right">
              <p class="text-slate-400 text-xs">Bosh yangiliklar</p>
              <p class="text-base sm:text-lg font-bold text-brand-400 mt-0.5">{{ featuredArticles }}</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, watch, nextTick } from 'vue'
import { useRouter } from 'vue-router'
import { ChevronRight, FileText, TrendingUp, Clock, AlertTriangle, BarChart3 } from '@lucide/vue'
import { Chart, registerables } from 'chart.js'
import { adminApi } from '@/api/admin'

Chart.register(...registerables)

const router = useRouter()
const loading = ref(true)
const loadingArticles = ref(true)
const error = ref(null)
const chartPeriod = ref('month') // UI toggle (backend currently returns daily last-30-days)
const articlesChartRef = ref(null)
let chartInstance = null

const dashboardData = ref(null)
const latestArticles = ref([])
const popularArticles = ref([])
const kpiCards = ref([])
const categoryData = ref([])

const chartPeriods = [
  { value: 'month', label: 'Oylik' },
  { value: 'week', label: 'Haftalik' },
]

const todayLabel = computed(() =>
  new Date().toLocaleDateString('uz-UZ', { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' })
)

const todayArticles = computed(() => dashboardData.value?.today_articles || 0)
const totalArticles = computed(() => dashboardData.value?.total_articles || 0)
const totalViews = computed(() => dashboardData.value?.total_views || 0)
const totalCategories = computed(() => dashboardData.value?.total_categories || 0)
const featuredArticles = computed(() => dashboardData.value?.featured_articles || 0)
const chartEmpty = computed(() => !(dashboardData.value?.articles_chart?.length))

function formatDate(d) {
  if (!d) return '-'
  return new Date(d).toLocaleDateString('uz-UZ', { day: '2-digit', month: 'short', year: 'numeric' })
}

function filterByCategory(slug) {
  router.push({ name: 'admin-articles', query: { category: slug } })
}

function buildKPIs(data) {
  const changes = data.changes || {}
  kpiCards.value = [
    {
      label: 'Jami Maqolalar', value: data.total_articles || 0,
      icon: FileText, cardBg: 'from-blue-950/40 to-slate-800/40', glow: 'bg-blue-500',
      iconBg: 'bg-blue-500/15', iconColor: 'text-blue-400', change: changes.total_articles ?? 0,
    },
    {
      label: "Jami Ko'rishlar", value: formatNumber(data.total_views),
      icon: TrendingUp, cardBg: 'from-emerald-950/40 to-slate-800/40', glow: 'bg-emerald-500',
      iconBg: 'bg-emerald-500/15', iconColor: 'text-emerald-400', change: changes.total_views ?? 0,
    },
    {
      label: 'Kategoriyalar', value: data.total_categories || 0,
      icon: BarChart3, cardBg: 'from-purple-950/40 to-slate-800/40', glow: 'bg-purple-500',
      iconBg: 'bg-purple-500/15', iconColor: 'text-purple-400', change: changes.total_categories ?? 0,
    },
    {
      label: "Bugun Qo'shilgan", value: data.today_articles || 0,
      icon: Clock, cardBg: 'from-amber-950/40 to-slate-800/40', glow: 'bg-amber-500',
      iconBg: 'bg-amber-500/15', iconColor: 'text-amber-400', change: changes.today_articles ?? 0,
    },
  ]
}

function buildCategoryData(data) {
  const catMap = data.category_stats || {}
  const entries = Object.entries(catMap).map(([label, raw]) => {
    const count = typeof raw === 'object' ? (raw.count || 0) : (raw || 0)
    const slug = typeof raw === 'object' ? (raw.slug || label) : label
    return { label, slug, count }
  })
  const total = entries.reduce((s, v) => s + v.count, 0) || 1
  const colors = ['#F59E0B', '#3B82F6', '#8B5CF6', '#10B981', '#EF4444', '#EC4899', '#06B6D4', '#84CC16']
  categoryData.value = entries
    .sort((a, b) => b.count - a.count)
    .slice(0, 8)
    .map((item, idx) => ({
      ...item,
      pct: Math.round((item.count / total) * 100),
      color: colors[idx % colors.length],
    }))
}

function destroyChart() {
  if (chartInstance) {
    chartInstance.destroy()
    chartInstance = null
  }
}

function buildArticlesChart(data) {
  if (!articlesChartRef.value) return
  destroyChart()

  const source = Array.isArray(data.articles_chart) ? data.articles_chart : []
  if (!source.length) return

  // "Haftalik" view: show last 7 days from the provided series
  const series = chartPeriod.value === 'week' ? source.slice(-7) : source
  const labels = series.map((d) => {
    const raw = d.date || d.label || ''
    const dt = new Date(raw)
    if (!isNaN(dt)) return `${String(dt.getDate()).padStart(2, '0')}.${String(dt.getMonth() + 1).padStart(2, '0')}`
    return raw
  })
  const values = series.map((d) => d.count || 0)

  chartInstance = new Chart(articlesChartRef.value, {
    type: 'bar',
    data: {
      labels,
      datasets: [{
        label: 'Maqolalar',
        data: values,
        backgroundColor: (ctx) => {
          const { chart } = ctx
          const { ctx: c, chartArea } = chart
          if (!chartArea) return 'rgba(36,87,201,0.6)'
          const g = c.createLinearGradient(0, chartArea.top, 0, chartArea.bottom)
          g.addColorStop(0, 'rgba(36,87,201,0.9)')
          g.addColorStop(1, 'rgba(36,87,201,0.1)')
          return g
        },
        borderColor: 'rgba(36,87,201,0.8)',
        borderWidth: 1,
        borderRadius: 8,
        borderSkipped: false,
        hoverBackgroundColor: 'rgba(59,130,246,0.95)',
      }],
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: { display: false },
        tooltip: {
          backgroundColor: '#0F172A',
          borderColor: '#334155',
          borderWidth: 1,
          titleColor: '#94A3B8',
          bodyColor: '#E2E8F0',
          padding: 12,
          cornerRadius: 10,
          callbacks: { label: (ctx) => `Maqolalar: ${ctx.parsed.y}` },
        },
      },
      scales: {
        x: {
          grid: { color: 'rgba(51,65,85,0.35)' },
          ticks: { color: '#94A3B8', font: { size: 11 }, maxRotation: 0, autoSkip: true, maxTicksLimit: 10 },
          border: { color: '#334155' },
        },
        y: {
          beginAtZero: true,
          grid: { color: 'rgba(51,65,85,0.25)' },
          ticks: { color: '#94A3B8', font: { size: 11 }, precision: 0 },
          border: { color: '#334155' },
        },
      },
    },
  })
}

function formatNumber(num) {
  if (!num) return '0'
  return new Intl.NumberFormat('uz-UZ').format(num)
}

async function loadDashboard() {
  loading.value = true
  loadingArticles.value = true
  error.value = null
  try {
    const [dashboardRes, articlesRes] = await Promise.all([
      adminApi.getDashboard(),
      adminApi.getArticles({ limit: 10, ordering: '-published_at' }),
    ])

    dashboardData.value = dashboardRes.data
    const articles = Array.isArray(articlesRes.data) ? articlesRes.data : []
    latestArticles.value = articles
    popularArticles.value = [...articles].sort((a, b) => (b.views || 0) - (a.views || 0)).slice(0, 5)

    buildKPIs(dashboardData.value)
    buildCategoryData(dashboardData.value)

    loading.value = false
    loadingArticles.value = false
    await nextTick()
    buildArticlesChart(dashboardData.value)
  } catch (e) {
    loading.value = false
    loadingArticles.value = false
    error.value = e.response?.data?.detail || e.message || "API bilan bog'lanishda xatolik"
  }
}

watch(chartPeriod, async () => {
  if (!dashboardData.value) return
  await nextTick()
  buildArticlesChart(dashboardData.value)
})

onMounted(loadDashboard)
</script>
