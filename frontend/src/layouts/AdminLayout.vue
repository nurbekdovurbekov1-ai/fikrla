<template>
  <div class="min-h-screen bg-slate-950 text-slate-100 flex">
    <!-- Mobile overlay -->
    <div
      v-if="sidebarOpen"
      class="fixed inset-0 bg-black/50 z-30 lg:hidden"
      @click="sidebarOpen = false"
    />

    <!-- Sidebar -->
    <aside
      class="fixed lg:static inset-y-0 left-0 z-40 w-64 bg-slate-900 border-r border-slate-800 flex flex-col transform transition-transform duration-200 lg:transform-none"
      :class="sidebarOpen ? 'translate-x-0' : '-translate-x-full lg:translate-x-0'"
    >
      <div class="h-16 px-5 flex items-center gap-3 border-b border-slate-800">
        <div class="w-9 h-9 rounded-xl bg-gradient-to-br from-brand-500 to-brand-700 flex items-center justify-center shadow-glow">
          <ShieldCheck class="w-5 h-5 text-white" />
        </div>
        <div class="min-w-0">
          <p class="font-bold text-white leading-tight">Fikrla.uz</p>
          <p class="text-[11px] text-slate-400">Admin panel</p>
        </div>
      </div>

      <nav class="flex-1 p-3 space-y-1 overflow-y-auto">
        <RouterLink
          v-for="item in navItems"
          :key="item.to"
          :to="item.to"
          class="admin-sidebar-link"
          :class="{ active: isActive(item.to) }"
          @click="sidebarOpen = false"
        >
          <component :is="item.icon" class="w-4 h-4 flex-shrink-0" />
          <span>{{ item.label }}</span>
        </RouterLink>
      </nav>

      <div class="p-3 border-t border-slate-800 space-y-2">
        <RouterLink
          to="/"
          class="admin-sidebar-link w-full"
          @click="sidebarOpen = false"
        >
          <ExternalLink class="w-4 h-4 flex-shrink-0" />
          <span>Saytni ko'rish</span>
        </RouterLink>
        <button class="admin-sidebar-link w-full text-left hover:!bg-red-500/10 hover:!text-red-300" @click="handleLogout">
          <LogOut class="w-4 h-4 flex-shrink-0" />
          <span>Chiqish</span>
        </button>
      </div>
    </aside>

    <!-- Main -->
    <div class="flex-1 min-w-0 flex flex-col">
      <header class="h-16 bg-slate-900/80 backdrop-blur border-b border-slate-800 px-4 sm:px-6 flex items-center justify-between gap-3 sticky top-0 z-20">
        <div class="flex items-center gap-3 min-w-0">
          <button
            class="lg:hidden p-2 -ml-2 rounded-lg text-slate-300 hover:bg-slate-800 hover:text-white"
            @click="sidebarOpen = true"
            aria-label="Menyuni ochish"
          >
            <Menu class="w-5 h-5" />
          </button>
          <div class="min-w-0">
            <p class="text-sm font-semibold text-white truncate">{{ pageTitle }}</p>
            <p class="text-[11px] text-slate-400 truncate hidden sm:block">Boshqaruv paneli</p>
          </div>
        </div>

        <div class="flex items-center gap-3">
          <div class="hidden sm:block text-right">
            <p class="text-sm font-medium text-white truncate max-w-[180px]">{{ auth.fullName || 'Administrator' }}</p>
            <p class="text-[11px] text-slate-400">Admin</p>
          </div>
          <div class="w-9 h-9 rounded-full bg-brand-600/30 border border-brand-500/40 flex items-center justify-center text-brand-200 font-semibold text-sm">
            {{ avatarLetter }}
          </div>
        </div>
      </header>

      <main class="flex-1 p-4 sm:p-6 overflow-x-hidden">
        <RouterView />
      </main>
    </div>
  </div>
</template>

<script setup>
import { computed, ref } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { LayoutDashboard, FileText, FolderTree, Image as ImageIcon, Settings, LogOut, ShieldCheck, Menu, ExternalLink } from '@lucide/vue'
import { useAuthStore } from '@/stores/auth'
import { useAlertStore } from '@/stores/alert'

const route = useRoute()
const router = useRouter()
const auth = useAuthStore()
const alert = useAlertStore()
const sidebarOpen = ref(false)

const navItems = [
  { to: '/admin/dashboard', label: 'Dashboard', icon: LayoutDashboard },
  { to: '/admin/articles', label: 'Maqolalar', icon: FileText },
  { to: '/admin/categories', label: 'Kategoriyalar', icon: FolderTree },
  { to: '/admin/banners', label: 'Bannerlar', icon: ImageIcon },
  { to: '/admin/settings', label: 'Sozlamalar', icon: Settings },
]

const pageTitle = computed(() => {
  const found = navItems.find((item) => isActive(item.to))
  return found?.label || 'Admin'
})

const avatarLetter = computed(() => {
  const name = auth.fullName || auth.user?.username || 'A'
  return name.charAt(0).toUpperCase()
})

function isActive(path) {
  return route.path === path || route.path.startsWith(path + '/')
}

async function handleLogout() {
  await auth.logout()
  alert.info('Tizimdan chiqdingiz')
  router.push('/admin/login')
}
</script>
