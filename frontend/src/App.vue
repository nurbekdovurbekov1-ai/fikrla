<template>
  <RouterView />

  <!-- Global alert / toast notifications -->
  <div class="fixed top-4 right-4 z-[100] flex flex-col gap-2 w-[calc(100%-2rem)] max-w-sm pointer-events-none">
    <TransitionGroup name="toast">
      <div
        v-for="alert in alertStore.alerts"
        :key="alert.id"
        class="pointer-events-auto flex items-start gap-2.5 rounded-xl border px-3.5 py-3 text-sm shadow-2xl backdrop-blur-xl"
        :class="alertClasses(alert.type)"
      >
        <component :is="alertIcon(alert.type)" class="w-4 h-4 flex-shrink-0 mt-0.5" />
        <p class="flex-1 leading-snug">{{ alert.message }}</p>
        <button
          class="flex-shrink-0 opacity-60 hover:opacity-100 transition-opacity"
          title="Yopish"
          @click="alertStore.dismiss(alert.id)"
        >
          <X class="w-4 h-4" />
        </button>
      </div>
    </TransitionGroup>
  </div>
</template>

<script setup>
import { CheckCircle2, AlertCircle, Info, X } from '@lucide/vue'
import { useAlertStore } from '@/stores/alert'

const alertStore = useAlertStore()

const styles = {
  success: 'bg-emerald-950/90 border-emerald-700/70 text-emerald-100',
  error: 'bg-red-950/90 border-red-700/70 text-red-100',
  info: 'bg-slate-900/95 border-slate-700/80 text-slate-100',
}

const icons = {
  success: CheckCircle2,
  error: AlertCircle,
  info: Info,
}

function alertClasses(type) {
  return styles[type] || styles.info
}

function alertIcon(type) {
  return icons[type] || icons.info
}
</script>

<style scoped>
.toast-enter-active,
.toast-leave-active {
  transition: opacity 0.2s ease, transform 0.2s ease;
}

.toast-enter-from,
.toast-leave-to {
  opacity: 0;
  transform: translateX(16px);
}
</style>
