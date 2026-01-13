import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ccvms.settings')
django.setup()

from django.contrib.auth import get_user_model
from volunteers.models import Volunteer
from ministries.models import Ministry

User = get_user_model()

print("--- Coordinators ---")
coordinators = User.objects.filter(role='coordinator')
for c in coordinators:
    print(f"Coordinator: {c.username} (ID: {c.id})")
    print(f"  Assigned Ministry: {c.assigned_ministry}")
    if c.assigned_ministry:
        volunteers = c.assigned_ministry.volunteers.all()
        print(f"  Volunteers in Ministry ({volunteers.count()}):")
        for v in volunteers:
            print(f"    - {v.user.get_full_name()} (ID: {v.id})")
    else:
        print("  WARNING: No ministry assigned!")

print("\n--- All Ministries ---")
for m in Ministry.objects.all():
    print(f"Ministry: {m.name} (ID: {m.id})")
    print(f"  Volunteers: {m.volunteers.count()}")

print("\n--- All Volunteers ---")
for v in Volunteer.objects.all():
    print(f"Volunteer: {v.user.get_full_name()} (ID: {v.id})")
    print(f"  Ministries: {[m.name for m in v.ministries.all()]}")
