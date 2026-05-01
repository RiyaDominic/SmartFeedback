import os
import django
from django.core.management import execute_from_command_line

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'feedback_system.settings')
django.setup()

from users.models import User

# Create superuser
user, created = User.objects.get_or_create(
    email='admin@example.com',
    defaults={
        'username': 'admin',
        'name': 'Admin User',
        'role': 'admin',
        'is_superuser': True,
        'is_staff': True,
        'is_active': True
    }
)

if created:
    user.set_password('admin123')
    user.save()
    print("Superuser created successfully!")
    print("Email: admin@example.com")
    print("Password: admin123")
else:
    print("Superuser already exists.")