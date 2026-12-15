from django.contrib import admin
from django.utils.html import format_html
from .models import (
    SiteSettings, Banner, About, NewsCategory, Article,
)

# Admin panel sozlamalari
admin.site.site_header = "Fikirla.uz Admin Paneli"
admin.site.site_title = "Fikirla.uz Admin"
admin.site.index_title = "Boshqaruv paneliga xush kelibsiz"


# ─────────────────────────────────────────
# Sayt sozlamalari
# ─────────────────────────────────────────
@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    """Sayt sozlamalari - faqat bitta yozuv"""

    fieldsets = (
        ("Brend", {
            "fields": ("logo", "site_title")
        }),
        ("Kontakt ma'lumotlari", {
            "fields": ("phone_main", "phone_whatsapp", "phone_extra", "email", "address", "map_location", "work_hours")
        }),
        ("Ijtimoiy tarmoqlar", {
            "fields": ("telegram_url", "instagram_url", "facebook_url", "youtube_url")
        }),
        ("Footer", {
            "fields": ("footer_about", "footer_copyright")
        }),
        ("SEO", {
            "fields": ("site_description", "og_image")
        }),
    )
    readonly_fields = ["updated_at"]

    def has_add_permission(self, request):
        # Faqat bitta yozuv bo'lishi uchun
        return not SiteSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(Banner)
class BannerAdmin(admin.ModelAdmin):
    list_display = ["title", "is_active", "order", "preview", "created_at"]
    list_editable = ["is_active", "order"]
    list_filter = ["is_active"]
    search_fields = ["title", "subtitle"]

    def preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="height:40px; border-radius:4px;">', obj.image.url)
        return "-"
    preview.short_description = "Ko'rinish"


@admin.register(About)
class AboutAdmin(admin.ModelAdmin):
    """Biz haqimizda sahifasi ma'lumotlari - bitta yozuv"""

    fieldsets = (
        ("Asosiy ma'lumotlar", {
            "fields": ("title", "subtitle", "content", "image", "image_preview", "experience_years")
        }),
        ("Statistika ko'rsatkichlari", {
            "fields": (
                ("stat_1_number", "stat_1_label"),
                ("stat_2_number", "stat_2_label"),
                ("stat_3_number", "stat_3_label"),
                ("stat_4_number", "stat_4_label"),
            )
        }),
        ("Missiya va qadriyatlar", {
            "fields": ("mission",)
        }),
    )
    readonly_fields = ["image_preview", "updated_at"]

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="max-height:180px; border-radius:8px;">', obj.image.url)
        return "Rasm yuklanmagan"
    image_preview.short_description = "Joriy rasm"

    def has_add_permission(self, request):
        return not About.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False




@admin.register(NewsCategory)
class NewsCategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "order", "article_count")
    prepopulated_fields = {"slug": ("name",)}
    list_editable = ["order"]

    def article_count(self, obj):
        return obj.articles.count()
    article_count.short_description = "Maqolalar soni"


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "author", "views", "is_featured", "is_published", "image_preview", "published_at")
    list_filter = ("category", "is_featured", "is_published")
    search_fields = ("title", "summary", "body")
    date_hierarchy = "published_at"
    list_editable = ["is_featured", "is_published"]
    prepopulated_fields = {"slug": ("title",)}
    readonly_fields = ["image_preview", "views"]

    fieldsets = (
        ("Asosiy ma'lumotlar", {
            "fields": ("title", "slug", "category", "author")
        }),
        ("Mazmun", {
            "fields": ("summary", "body")
        }),
        ("Rasm", {
            "fields": ("image", "image_preview")
        }),
        ("Sozlamalar", {
            "fields": ("is_featured", "is_published", "views")
        }),
        ("Sana", {
            "fields": ("published_at",)
        }),
    )

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="max-height:120px; border-radius:8px;">', obj.image.url)
        return "Rasm yuklanmagan"
    image_preview.short_description = "Rasm ko'rinishi"


