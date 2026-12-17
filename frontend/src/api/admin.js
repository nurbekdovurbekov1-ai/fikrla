import api from './axios'

export const adminApi = {
  getDashboard: () => api.get('/admin/dashboard/'),
  getArticles: (params = {}) => api.get('/admin/articles/', { params }),
  getArticle: (id) => api.get(`/admin/articles/${id}/`),
  getCategories: () => api.get('/admin/categories/'),
}
