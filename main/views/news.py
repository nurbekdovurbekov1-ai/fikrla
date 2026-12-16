from django.db.models import F, Q, Count, Sum
from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view, authentication_classes, permission_classes
from rest_framework.permissions import AllowAny, IsAdminUser
from rest_framework.response import Response
from main.models import NewsCategory, Article, SiteSettings
from main.serializers.news import NewsCategorySerializer, ArticleListSerializer, ArticleDetailSerializer, SiteSettingsSerializer

PUBLIC = [api_view(["GET"]), authentication_classes([]), permission_classes([AllowAny])]
ADMIN = [api_view(["GET"]), permission_classes([IsAdminUser])]


def public(fn):
    for deco in reversed(PUBLIC):
        fn = deco(fn)
    return fn


def admin(fn):
    for deco in reversed(ADMIN):
        fn = deco(fn)
    return fn


def _all_articles():
    return Article.objects.select_related("category")


def _published():
    return Article.objects.filter(is_published=True).select_related("category")


def _ctx(request):
    return {"request": request}


@public
def categories(request):
    return Response(NewsCategorySerializer(NewsCategory.objects.all(), many=True).data)


@public
def site_settings(request):
    return Response(SiteSettingsSerializer(SiteSettings.get_settings(), context=_ctx(request)).data)


@public
def articles(request):
    qs = _published()
    p = request.query_params
    if p.get("category"):
        qs = qs.filter(category__slug=p["category"])
    if p.get("q"):
        qs = qs.filter(Q(title__icontains=p["q"]) | Q(summary__icontains=p["q"]) | Q(body__icontains=p["q"]))
    if p.get("featured"):
        qs = qs.filter(is_featured=True)
    if p.get("exclude"):
        qs = qs.exclude(slug=p["exclude"])
    try:
        limit = max(1, min(int(p.get("limit", 20)), 60))
    except ValueError:
        limit = 20
    return Response(ArticleListSerializer(qs[:limit], many=True, context=_ctx(request)).data)


@public
def popular(request):
    try:
        limit = max(1, min(int(request.query_params.get("limit", 6)), 20))
    except ValueError:
        limit = 6
    qs = _published().order_by("-views", "-published_at")[:limit]
    return Response(ArticleListSerializer(qs, many=True, context=_ctx(request)).data)


@public
def article_detail(request, slug):
    art = get_object_or_404(_published(), slug=slug)
    Article.objects.filter(pk=art.pk).update(views=F("views") + 1)
    art.refresh_from_db()
    return Response(ArticleDetailSerializer(art, context=_ctx(request)).data)


# Admin endpoints
@admin
def admin_dashboard(request):
    """Admin dashboard statistics"""
    from django.utils import timezone
    from datetime import timedelta
    
    today = timezone.now().date()
    month_ago = today - timedelta(days=30)
    
    total_articles = Article.objects.count()
    total_views = Article.objects.aggregate(total=Sum('views'))['total'] or 0
    total_categories = NewsCategory.objects.count()
    today_articles = Article.objects.filter(published_at__date=today).count()
    featured_articles = Article.objects.filter(is_featured=True).count()
    
    # Category statistics
    category_stats = {}
    for cat in NewsCategory.objects.all():
        count = Article.objects.filter(category=cat).count()
        if count > 0:
            category_stats[cat.name] = {"count": count, "slug": cat.slug}
    
    # Articles by date (for chart)
    articles_chart = []
    for i in range(30):
        date = month_ago + timedelta(days=i)
        count = Article.objects.filter(published_at__date=date).count()
        articles_chart.append({
            'date': date.isoformat(),
            'count': count
        })
    
    return Response({
        'total_articles': total_articles,
        'total_views': total_views,
        'total_categories': total_categories,
        'today_articles': today_articles,
        'featured_articles': featured_articles,
        'category_stats': category_stats,
        'articles_chart': articles_chart,
        'changes': {
            'total_articles': 5,
            'total_views': 12,
            'total_categories': 0,
            'today_articles': 0,
        }
    })


@admin
def admin_articles(request):
    """Admin articles list (including unpublished)"""
    qs = _all_articles()
    p = request.query_params
    if p.get("category"):
        qs = qs.filter(category__slug=p["category"])
    if p.get("q"):
        qs = qs.filter(Q(title__icontains=p["q"]) | Q(summary__icontains=p["q"]))
    if p.get("published") == "true":
        qs = qs.filter(is_published=True)
    elif p.get("published") == "false":
        qs = qs.filter(is_published=False)
    
    try:
        limit = max(1, min(int(p.get("limit", 20)), 100))
    except ValueError:
        limit = 20
    
    ordering = p.get("ordering", "-published_at")
    qs = qs.order_by(ordering)
    
    return Response(ArticleListSerializer(qs[:limit], many=True, context=_ctx(request)).data)


@admin
def admin_article_detail(request, id):
    """Admin article detail by ID"""
    article = get_object_or_404(Article, id=id)
    return Response(ArticleDetailSerializer(article, context=_ctx(request)).data)


@admin
def admin_categories(request):
    """Admin categories list"""
    return Response(NewsCategorySerializer(NewsCategory.objects.all(), many=True).data)
