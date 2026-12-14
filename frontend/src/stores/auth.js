import { defineStore } from 'pinia'
import api from '@/api/axios'

function readUser() {
  try {
    return JSON.parse(localStorage.getItem('user') || 'null')
  } catch {
    return null
  }
}

export const useAuthStore = defineStore('auth', {
  state: () => ({
    token: localStorage.getItem('token') || '',
    user: readUser(),
  }),

  getters: {
    isAuthenticated: (state) => !!state.token,
    isAdmin: (state) => state.user?.role === 'admin',
    fullName: (state) => state.user?.full_name || state.user?.username || '',
  },

  actions: {
    async login(login, password) {
      try {
        const { data } = await api.post('/auth/login/', { username: login, password })
        this.setAuth(data.token, data.user)
        return { success: true, user: data.user }
      } catch (e) {
        const data = e.response?.data
        const error =
          data?.detail ||
          data?.non_field_errors?.[0] ||
          (typeof data === 'string' ? data : null) ||
          "Server bilan bog'lanib bo'lmadi. Backend ishlayotganini tekshiring."
        return { success: false, error }
      }
    },

    setAuth(token, user) {
      this.token = token
      this.user = user
      localStorage.setItem('token', token)
      localStorage.setItem('user', JSON.stringify(user))
    },

    async fetchMe() {
      try {
        const { data } = await api.get('/auth/me/')
        this.user = data
        localStorage.setItem('user', JSON.stringify(data))
        return data
      } catch {
        return null
      }
    },

    async logout() {
      try {
        if (this.token) await api.post('/auth/logout/')
      } catch {
        // token allaqachon yaroqsiz bo'lishi mumkin — baribir tozalaymiz
      }
      this.clear()
    },

    clear() {
      this.token = ''
      this.user = null
      localStorage.removeItem('token')
      localStorage.removeItem('user')
    },
  },
})
