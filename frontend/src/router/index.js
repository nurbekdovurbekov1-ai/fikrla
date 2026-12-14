import { createRouter, createWebHistory } from 'vue-router'

// Lazy-load client pages
const HomeView       = () => import('@/views/client/HomeView.vue')
const ListView       = () => import('@/views/client/ListView.vue')
const ArticleView    = () => import('@/views/client/ArticleView.vue')
const ContactView    = () => import('@/views/client/ContactView.vue')
const AboutView      = () => import('@/views/client/AboutView.vue')

// Lazy-load admin pages
const AdminLogin       = () => import('@/views/admin/LoginView.vue')
const AdminDashboard   = () => import('@/views/admin/DashboardView.vue')
const AdminArticles    = () => import('@/views/admin/ArticlesView.vue')
const AdminCategories  = () => import('@/views/admin/CategoriesView.vue')
const AdminBanners     = () => import('@/views/admin/BannersView.vue')
const AdminSettings    = () => import('@/views/admin/SettingsView.vue')

// Layouts
const ClientLayout = () => import('@/layouts/ClientLayout.vue')
const AdminLayout  = () => import('@/layouts/AdminLayout.vue')

const routes = [
  {
    path: '/',
    component: ClientLayout,
    children: [
      { path: '',                name: 'home',     component: HomeView },
      { path: 'category/:slug',  name: 'category', component: ListView },
      { path: 'search',          name: 'search',   component: ListView },
      { path: 'news/:slug',      name: 'article',  component: ArticleView },
      { path: 'contact',  name: 'contact',    component: ContactView },
      { path: 'about',    name: 'about',      component: AboutView },
    ]
  },
  {
    path: '/admin/login',
    name: 'admin-login',
    component: AdminLogin,
  },
  {
    path: '/dashboard',
    redirect: '/admin/dashboard',
  },
  {
    path: '/admin',
    component: AdminLayout,
    meta: { requiresAdmin: true },
    children: [
      { path: '',           redirect: '/admin/dashboard' },
      { path: 'dashboard',  name: 'admin-dashboard',      component: AdminDashboard },
      { path: 'articles',   name: 'admin-articles',       component: AdminArticles },
      { path: 'categories', name: 'admin-categories',       component: AdminCategories },
      { path: 'banners',    name: 'admin-banners',         component: AdminBanners },
      { path: 'settings',   name: 'admin-settings',        component: AdminSettings },
    ]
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
router.beforeEach((to, from, next) => {
  const token = localStorage.getItem('token')
  const user = JSON.parse(localStorage.getItem('user') || 'null')
  const isAdmin = user?.role === 'admin'

  // If already logged in as admin and visiting /admin/login -> redirect to dashboard
  if (to.path === '/admin/login') {
    if (token && isAdmin) {
      return next('/admin/dashboard')
    }
    return next()
  }

  // Protected client routes only
  if (to.meta.requiresAuth && !token) {
    window.dispatchEvent(new CustomEvent('auth:open-modal'))
    return next('/')
  }

  // Admin panel himoyasi
  if (to.matched.some((record) => record.meta.requiresAdmin)) {
    if (!token || !isAdmin) {
      return next({ path: '/admin/login', query: { redirect: to.fullPath } })
    }
  }

  next()
})

export default router
