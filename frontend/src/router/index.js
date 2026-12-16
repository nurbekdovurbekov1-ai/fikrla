import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

// Lazy-load client pages
const HomeView       = () => import('@/views/client/HomeView.vue')
const ListView       = () => import('@/views/client/ListView.vue')
const ArticleView    = () => import('@/views/client/ArticleView.vue')
const ContactView    = () => import('@/views/client/ContactView.vue')
const AboutView      = () => import('@/views/client/AboutView.vue')

// Layouts
const ClientLayout = () => import('@/layouts/ClientLayout.vue')
const AdminLayout  = () => import('@/layouts/AdminLayout.vue')

// Admin pages
const AdminLoginView      = () => import('@/views/admin/LoginView.vue')
const AdminDashboardView  = () => import('@/views/admin/DashboardView.vue')
const AdminArticlesView   = () => import('@/views/admin/ArticlesView.vue')
const AdminCategoriesView = () => import('@/views/admin/CategoriesView.vue')
const AdminBannersView    = () => import('@/views/admin/BannersView.vue')
const AdminSettingsView   = () => import('@/views/admin/SettingsView.vue')

const routes = [
  {
    path: '/',
    component: ClientLayout,
    children: [
      { path: '',                name: 'home',     component: HomeView },
      { path: 'category/:slug',  name: 'category', component: ListView },
      { path: 'search',          name: 'search',   component: ListView },
      { path: 'news/:slug',      name: 'article',  component: ArticleView },
      { path: 'contact',         name: 'contact',  component: ContactView },
      { path: 'about',           name: 'about',    component: AboutView },
    ]
  },

  // Admin
  { path: '/admin', redirect: '/admin/dashboard' },
  {
    path: '/admin/login',
    name: 'admin-login',
    component: AdminLoginView,
    meta: { guestAdmin: true },
  },
  {
    path: '/admin',
    component: AdminLayout,
    meta: { requiresAdmin: true },
    children: [
      { path: 'dashboard',  name: 'admin-dashboard',  component: AdminDashboardView },
      { path: 'articles',   name: 'admin-articles',   component: AdminArticlesView },
      { path: 'categories', name: 'admin-categories', component: AdminCategoriesView },
      { path: 'banners',    name: 'admin-banners',    component: AdminBannersView },
      { path: 'settings',   name: 'admin-settings',   component: AdminSettingsView },
    ],
  },

  { path: '/:pathMatch(.*)*', redirect: '/' }
]

const router = createRouter({
  history: createWebHistory(),
  routes,
  scrollBehavior(to, from, savedPosition) {
    if (savedPosition) return savedPosition
    if (to.hash) return { el: to.hash, behavior: 'smooth' }
    return { top: 0, behavior: 'smooth' }
  },
})

// Navigation guard
router.beforeEach(async (to) => {
  const token = localStorage.getItem('token')
  const auth = useAuthStore()

  // Ensure we have user info when token exists (e.g. page refresh)
  if (token && !auth.user) {
    await auth.fetchMe()
  }

  const isAdmin = !!token && auth.isAdmin

  if (to.meta.requiresAdmin) {
    if (!token) {
      return { name: 'admin-login', query: { redirect: to.fullPath } }
    }
    if (!isAdmin) {
      return { name: 'admin-login', query: { redirect: to.fullPath } }
    }
  }

  if (to.meta.guestAdmin && isAdmin) {
    return { name: 'admin-dashboard' }
  }

  return true
})

export default router
