import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ccvms.settings')
django.setup()

from django.contrib.auth import get_user_model
from volunteers.models import Volunteer
from ministries.models import Ministry

User = get_user_model()

# Get the ministry
ministry = Ministry.objects.get(name="Nyamirambo Parish")

# Create a user for the volunteer
username = "volunteer_test"
if not User.objects.filter(username=username).exists():
    user = User.objects.create_user(username=username, email="test@example.com", password="password123", role='volunteer')
    print(f"Created user: {user.username}")
else:
    user = User.objects.get(username=username)
    print(f"User {user.username} already exists")

# Create volunteer profile
if not hasattr(user, 'volunteer_profile'):
    volunteer = Volunteer.objects.create(
        user=user,
        gender='M',
        age=25,
        interests="Helping out",
        skills="Coding",
        availability="Weekends"
    )
    print(f"Created volunteer profile for {user.username}")
else:
    volunteer = user.volunteer_profile
    print(f"Volunteer profile already exists for {user.username}")

# Assign to ministry
ministry.volunteers.add(volunteer)
print(f"Assigned {user.username} to {ministry.name}")
