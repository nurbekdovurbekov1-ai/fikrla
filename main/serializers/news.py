from rest_framework import serializers
from main.models import NewsCategory, Article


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
