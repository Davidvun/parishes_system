from django.contrib import admin
from .models import Volunteer, TrainingMaterial, TrainingProgress

@admin.register(Volunteer)
class VolunteerAdmin(admin.ModelAdmin):
    list_display = ['user', 'gender', 'age', 'date_joined', 'is_trained', 'is_active']
    list_filter = ['gender', 'is_active', 'date_joined', 'is_trained']
    search_fields = ['user__first_name', 'user__last_name', 'user__email', 'skills', 'interests']

@admin.register(TrainingMaterial)
class TrainingMaterialAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('title', 'description')

@admin.register(TrainingProgress)
class TrainingProgressAdmin(admin.ModelAdmin):
    list_display = ('user', 'material', 'completed', 'completed_at')
    list_filter = ('completed',)
    search_fields = ('user__username', 'material__title')
