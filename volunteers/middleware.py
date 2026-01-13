from django.shortcuts import redirect
from django.urls import reverse
from django.contrib import messages

class TrainingAccessMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.user.is_authenticated:
            # If volunteer is pending approval
            if request.user.is_volunteer_user() and request.user.is_pending_approval():
                # Allow access to training dashboard, media files (certificates/materials), and logout
                allowed_paths = [
                    reverse('volunteers:training_dashboard'),
                    reverse('volunteers:complete_material', kwargs={'material_id': 0}).split('0')[0],
                    reverse('volunteers:generate_certificate'),
                    reverse('accounts:logout'),
                ]
                
                path = request.path
                is_allowed = any(path.startswith(p) for p in allowed_paths)
                
                # Also allow media files so they can view materials
                if path.startswith('/media/'):
                    is_allowed = True
                
                if not is_allowed:
                    messages.warning(request, "Please complete your training first.")
                    return redirect('volunteers:training_dashboard')
                    
        return self.get_response(request)
