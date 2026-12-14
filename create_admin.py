import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth import get_user_model

User = get_user_model()

# Create superuser if it doesn't exist
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser(
        username='admin',
        email='admin@fikirla.uz',
        password='admin123'
    )
    print("Superuser yaratildi!")
    print("Username: admin")
    print("Password: admin123")
else:
    print("Superuser allaqachon mavjud.")
