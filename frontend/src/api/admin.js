import api from './axios'

export const adminApi = {
  // Dashboard
  getDashboard: (params = {}) => api.get('/admin/dashboard/', { params }),

  // Articles
  getArticles: (params = {}) => api.get('/admin/articles/', { params }),
  getArticle: (id) => api.get(`/admin/articles/${id}/`),
  
  // Categories
  getCategories: () => api.get('/admin/categories/'),
}
