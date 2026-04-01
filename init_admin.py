import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'careon.settings')
django.setup()

from core.models import CustomUser

def create_admin():
    try:
        user, created = CustomUser.objects.get_or_create(username='careon')
        if created:
            user.set_password('careon12345')
            user.is_superuser = True
            user.is_staff = True
            user.role = 'admin'
            user.save()
            print("Admin user 'careon' created successfully.")
        else:
            print("Admin user 'careon' already exists.")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    create_admin()
