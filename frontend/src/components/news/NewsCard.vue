<template>
  <RouterLink :to="`/news/${a.slug}`" class="group block">
    <!-- Katta (bosh) yangilik -->
    <div v-if="variant === 'lead'" class="relative overflow-hidden rounded-lg aspect-[16/10] md:aspect-[16/9]">
      <img v-if="a.image" :src="a.image" :alt="a.title" class="absolute inset-0 w-full h-full object-cover group-hover:scale-105 transition duration-500" />
      <div v-else class="absolute inset-0 bg-gradient-to-br" :class="coverClass(a)" />
      <div class="absolute inset-0 bg-gradient-to-t from-black/80 via-black/20 to-transparent" />
      <div class="absolute bottom-0 p-4 md:p-6 text-white">
        <span class="text-xs font-bold uppercase tracking-wide bg-red-600 px-2 py-0.5 rounded">{{ a.category.name }}</span>
        <h2 class="mt-2 text-xl md:text-3xl font-extrabold leading-tight group-hover:underline">{{ a.title }}</h2>
        <p class="mt-1 text-xs text-white/80">{{ fmtDate(a.published_at) }} · {{ fmtTime(a.published_at) }}</p>
      </div>
    </div>

    <!-- Ro'yxat qatori -->
    <div v-else-if="variant === 'row'" class="flex gap-3">
      <div class="relative w-28 h-20 flex-shrink-0 overflow-hidden rounded-md">
        <img v-if="a.image" :src="a.image" :alt="a.title" class="w-full h-full object-cover" />
        <div v-else class="w-full h-full bg-gradient-to-br" :class="coverClass(a)" />
      </div>
      <div class="min-w-0">
        <h3 class="font-semibold leading-snug text-slate-900 dark:text-slate-100 group-hover:text-red-600 line-clamp-3">{{ a.title }}</h3>
        <p class="mt-1 text-xs text-slate-500"><span class="text-red-600 font-semibold">{{ a.category.name }}</span> · {{ fmtTime(a.published_at) }}</p>
      </div>
    </div>

    <!-- Oddiy karta -->
    <div v-else>
      <div class="relative overflow-hidden rounded-lg aspect-video">
        <img v-if="a.image" :src="a.image" :alt="a.title" class="w-full h-full object-cover group-hover:scale-105 transition duration-500" />
        <div v-else class="w-full h-full bg-gradient-to-br" :class="coverClass(a)" />
      </div>
      <h3 class="mt-2 font-bold leading-snug text-slate-900 dark:text-slate-100 group-hover:text-red-600 line-clamp-3">{{ a.title }}</h3>
      <p class="mt-1 text-xs text-slate-500"><span class="text-red-600 font-semibold">{{ a.category.name }}</span> · {{ fmtDate(a.published_at) }}</p>
    </div>
  </RouterLink>
</template>

<script setup>
import { fmtDate, fmtTime, coverClass } from '@/utils/news'

defineProps({
  a: { type: Object, required: true },
  variant: { type: String, default: 'card' },
})
</script>
