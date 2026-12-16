<template>
  <div class="space-y-5">
    <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
      <div>
        <h1 class="text-xl sm:text-2xl font-bold text-white tracking-tight">Bannerlar</h1>
        <p class="text-slate-400 text-xs sm:text-sm mt-0.5">Sayt bannerlarini boshqarish</p>
      </div>
    </div>

    <div class="bg-slate-800/80 rounded-2xl p-6 border border-slate-700/70 backdrop-blur-sm shadow-sm text-center py-12">
      <ImagePlus class="w-12 h-12 mx-auto mb-4 text-slate-500" />
      <p class="text-slate-400">Bannerlar boshqaruvi hozircha Django admin panel orqali amalga oshiriladi</p>
      <a href="http://127.0.0.1:8000/admin/" target="_blank" class="inline-block mt-4 text-brand-400 hover:text-brand-300 text-sm">
        Django Admin Panelga o'tish →
      </a>
    </div>
  </div>
</template>

<script setup>
import { ImagePlus } from '@lucide/vue'
</script>
