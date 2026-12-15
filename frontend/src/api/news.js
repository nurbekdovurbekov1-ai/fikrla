import api from './axios'

export const newsApi = {
  categories: ()            => api.get('/news/categories/'),
  articles: (params = {})   => api.get('/news/articles/', { params }),
  popular: (limit = 6)      => api.get('/news/articles/popular/', { params: { limit } }),
  article: (slug)           => api.get(`/news/articles/${slug}/`),
  settings: ()              => api.get('/news/settings/'),
}
