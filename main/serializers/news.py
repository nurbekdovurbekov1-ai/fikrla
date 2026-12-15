from rest_framework import serializers
from main.models import NewsCategory, Article, SiteSettings


class NewsCategorySerializer(serializers.ModelSerializer):
    article_count = serializers.IntegerField(source="articles.count", read_only=True)

    class Meta:
        model = NewsCategory
        fields = ["id", "name", "slug", "order", "article_count"]


class ArticleListSerializer(serializers.ModelSerializer):
    category = NewsCategorySerializer(read_only=True)

    class Meta:
        model = Article
        fields = ["id", "title", "slug", "summary", "image", "category", "author", "views", "is_featured", "published_at"]


class ArticleDetailSerializer(ArticleListSerializer):
    class Meta(ArticleListSerializer.Meta):
        fields = ArticleListSerializer.Meta.fields + ["body"]


class SiteSettingsSerializer(serializers.ModelSerializer):
    class Meta:
        model = SiteSettings
        fields = [
            "logo",
            "site_title",
            "site_description",
            "footer_about",
            "footer_copyright",
            "phone_main",
            "phone_whatsapp",
            "email",
            "address",
            "work_hours",
            "telegram_url",
            "instagram_url",
            "facebook_url",
            "youtube_url",
        ]
