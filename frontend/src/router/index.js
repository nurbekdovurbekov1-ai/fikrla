import { createRouter, createWebHistory } from 'vue-router'

// Lazy-load client pages
const HomeView       = () => import('@/views/client/HomeView.vue')
const ListView       = () => import('@/views/client/ListView.vue')
const ArticleView    = () => import('@/views/client/ArticleView.vue')
const ContactView    = () => import('@/views/client/ContactView.vue')
const AboutView      = () => import('@/views/client/AboutView.vue')

// Layouts
const ClientLayout = () => import('@/layouts/ClientLayout.vue')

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

  // Protected client routes only
  if (to.meta.requiresAuth && !token) {
    window.dispatchEvent(new CustomEvent('auth:open-modal'))
    return next('/')
  }

  next()
})

export default router
