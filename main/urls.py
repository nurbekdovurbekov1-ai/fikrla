from django.urls import path
from .views import news, auth

urlpatterns = [
    # Autentifikatsiya (admin panel)
    path('auth/login/', auth.login, name='auth-login'),
    path('auth/me/', auth.me, name='auth-me'),
    path('auth/logout/', auth.logout, name='auth-logout'),

    # Yangiliklar (ommaviy)
    path('news/categories/', news.categories, name='news-categories'),
    path('news/articles/', news.articles, name='news-articles'),
    path('news/articles/popular/', news.popular, name='news-popular'),
    path('news/articles/<slug:slug>/', news.article_detail, name='news-article'),
    path('news/settings/', news.site_settings, name='news-settings'),
    
    # Admin endpoints
    path('admin/dashboard/', news.admin_dashboard, name='admin-dashboard'),
    path('admin/articles/', news.admin_articles, name='admin-articles'),
    path('admin/articles/<int:id>/', news.admin_article_detail, name='admin-article-detail'),
    path('admin/categories/', news.admin_categories, name='admin-categories'),
]
