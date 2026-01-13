from django.contrib.auth.backends import ModelBackend
from .models import User

class CustomAuthBackend(ModelBackend):
    def user_can_authenticate(self, user):
        """
        By default, Django's ModelBackend checks is_active.
        We want to ensure they can login if they are active, even if pending.
        """
        return user.is_active and not getattr(user, 'is_suspended', False)
