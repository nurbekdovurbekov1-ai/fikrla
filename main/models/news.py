import re
from django.db import models
from django.utils import timezone


def slugify_uz(text):
    text = text.lower().replace("ʻ", "").replace("ʼ", "").replace("'", "").replace("o‘", "o").replace("g‘", "g")
    return re.sub(r"[^a-z0-9]+", "-", text).strip("-")[:90] or "yangilik"


class NewsCategory(models.Model):
    name = models.CharField(max_length=80, verbose_name="Nomi")
    slug = models.SlugField(max_length=100, unique=True, blank=True, verbose_name="Slug")
    order = models.PositiveSmallIntegerField(default=0, verbose_name="Tartib")

    class Meta:
        verbose_name = "Yangilik bo'limi"
        verbose_name_plural = "Yangilik bo'limlari"
        ordering = ["order", "name"]

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify_uz(self.name)
        super().save(*args, **kwargs)


class Article(models.Model):
    title = models.CharField(max_length=255, verbose_name="Sarlavha")
    slug = models.SlugField(max_length=280, unique=True, blank=True, verbose_name="Slug")
    summary = models.TextField(blank=True, verbose_name="Qisqa mazmun")
    body = models.TextField(verbose_name="Matn (abzaslar bo'sh qator bilan ajratiladi)")
    image = models.ImageField(upload_to="articles/", blank=True, null=True, verbose_name="Muqova rasmi")
    category = models.ForeignKey(NewsCategory, on_delete=models.CASCADE, related_name="articles", verbose_name="Bo'lim")
    author = models.CharField(max_length=80, blank=True, verbose_name="Muallif")
    views = models.PositiveIntegerField(default=0, verbose_name="Ko'rishlar")
    is_featured = models.BooleanField(default=False, verbose_name="Bosh yangilik")
    is_published = models.BooleanField(default=True, verbose_name="E'lon qilingan")
    published_at = models.DateTimeField(default=timezone.now, verbose_name="Sana")

    class Meta:
        verbose_name = "Maqola"
        verbose_name_plural = "Maqolalar"
        ordering = ["-published_at"]

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            base, n = slugify_uz(self.title), 1
            self.slug = base
            while Article.objects.filter(slug=self.slug).exclude(pk=self.pk).exists():
                n += 1
                self.slug = f"{base}-{n}"
        super().save(*args, **kwargs)
