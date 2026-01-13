import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ccvms.settings')
django.setup()

from django.contrib.auth import get_user_model
from volunteers.models import Volunteer
from ministries.models import Ministry

User = get_user_model()

print("--- All Users with Role 'Volunteer' ---")
users = User.objects.filter(role='volunteer')
for u in users:
    print(f"User: {u.username} (ID: {u.id})")
    print(f"  Email: {u.email}")
    print(f"  Approval Status: {u.approval_status}")
    
    if hasattr(u, 'volunteer_profile'):
        v = u.volunteer_profile
        print(f"  Volunteer Profile ID: {v.id}")
        ministries = v.ministries.all()
        if ministries:
            print(f"  Assigned Ministries: {[m.name for m in ministries]}")
        else:
            print(f"  Assigned Ministries: NONE")
    else:
        print("  WARNING: No Volunteer Profile created!")
    print("-" * 20)

print("\n--- Coordinator Info ---")
coordinators = User.objects.filter(role='coordinator')
for c in coordinators:
    print(f"Coordinator: {c.username} (ID: {c.id})")
    print(f"  Assigned Ministry: {c.assigned_ministry}")
