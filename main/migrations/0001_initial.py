import django.db.models.deletion
import django.utils.timezone
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="NewsCategory",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=80, verbose_name="Nomi")),
                ("slug", models.SlugField(blank=True, max_length=100, unique=True, verbose_name="Slug")),
                ("order", models.PositiveSmallIntegerField(default=0, verbose_name="Tartib")),
            ],
            options={"verbose_name": "Yangilik bo'limi", "verbose_name_plural": "Yangilik bo'limlari", "ordering": ["order", "name"]},
        ),
        migrations.CreateModel(
            name="Article",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=255, verbose_name="Sarlavha")),
                ("slug", models.SlugField(blank=True, max_length=280, unique=True, verbose_name="Slug")),
                ("summary", models.TextField(blank=True, verbose_name="Qisqa mazmun")),
                ("body", models.TextField(verbose_name="Matn (abzaslar bo'sh qator bilan ajratiladi)")),
                ("image", models.ImageField(blank=True, null=True, upload_to="articles/", verbose_name="Muqova rasmi")),
                ("author", models.CharField(blank=True, max_length=80, verbose_name="Muallif")),
                ("views", models.PositiveIntegerField(default=0, verbose_name="Ko'rishlar")),
                ("is_featured", models.BooleanField(default=False, verbose_name="Bosh yangilik")),
                ("is_published", models.BooleanField(default=True, verbose_name="E'lon qilingan")),
                ("published_at", models.DateTimeField(default=django.utils.timezone.now, verbose_name="Sana")),
                ("category", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="articles", to="main.newscategory", verbose_name="Bo'lim")),
            ],
            options={"verbose_name": "Maqola", "verbose_name_plural": "Maqolalar", "ordering": ["-published_at"]},
        ),
    ]
