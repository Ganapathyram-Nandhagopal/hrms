import os
import django
from django.contrib.auth import authenticate

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'horilla.settings')
django.setup()

from django.contrib.auth import get_user_model

User = get_user_model()
username = 'admin'
password = 'admin_password_123'

try:
    user = User.objects.get(username=username)
    user.set_password(password)
    user.save()
    print(f"Password for '{username}' has been reset to '{password}'.")
    
    # Verify
    user = authenticate(username=username, password=password)
    if user is not None:
        print("Authentication successful.")
    else:
        print("Authentication failed after reset.")

except User.DoesNotExist:
    print(f"User '{username}' does not exist. Creating...")
    User.objects.create_superuser(username, 'admin@example.com', password)
    print(f"Superuser '{username}' created.")
