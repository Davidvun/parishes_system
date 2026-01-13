from django import forms
from .models import VolunteerEvaluation, EventFeedback, CoordinatorEvaluation
from accounts.models import User

class VolunteerEvaluationForm(forms.ModelForm):
    class Meta:
        model = VolunteerEvaluation
        fields = ['volunteer', 'event', 'rating', 'comments']
        widgets = {
            'comments': forms.Textarea(attrs={'rows': 4}),
        }
    
    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
        if user and user.is_priest():
            ministry = user.get_managed_ministry()
            if ministry:
                from volunteers.models import Volunteer
                self.fields['volunteer'].queryset = Volunteer.objects.filter(ministries=ministry, is_active=True)

class CoordinatorEvaluationForm(forms.ModelForm):
    class Meta:
        model = CoordinatorEvaluation
        fields = ['coordinator', 'event', 'rating', 'comments']
        widgets = {
            'comments': forms.Textarea(attrs={'rows': 4}),
        }
    
    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
        if user and user.is_priest():
            ministry = user.get_managed_ministry()
            if ministry:
                self.fields['coordinator'].queryset = User.objects.filter(role='coordinator', assigned_ministry=ministry)

class EventFeedbackForm(forms.ModelForm):
    class Meta:
        model = EventFeedback
        fields = ['event', 'feedback', 'suggestions', 'would_participate_again']
        widgets = {
            'feedback': forms.Textarea(attrs={'rows': 4}),
            'suggestions': forms.Textarea(attrs={'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
        if user and hasattr(user, 'volunteer_profile'):
            self.fields['event'].queryset = user.volunteer_profile.assigned_events.all()
