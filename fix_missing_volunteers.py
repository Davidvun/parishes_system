import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ccvms.settings')
django.setup()

from django.contrib.auth import get_user_model
from volunteers.models import Volunteer
from ministries.models import Ministry

User = get_user_model()
ministry = Ministry.objects.get(name="Nyamirambo Parish")

print(f"Target Ministry: {ministry.name}")

# 1. Fix users with missing profiles
users_without_profile = User.objects.filter(role='volunteer', volunteer_profile__isnull=True)
for user in users_without_profile:
    print(f"Creating profile for {user.username}...")
    Volunteer.objects.create(
        user=user,
        gender='M', # Default
        age=20,     # Default
        interests="General volunteering",
        skills="General",
        availability="Weekends"
    )

# 2. Assign all volunteers to the ministry
all_volunteers = Volunteer.objects.all()
for vol in all_volunteers:
    if ministry not in vol.ministries.all():
        print(f"Assigning {vol.user.username} to {ministry.name}...")
        ministry.volunteers.add(vol)
    else:
        print(f"{vol.user.username} is already assigned.")

print("Done! All volunteers should now be visible to the coordinator.")
