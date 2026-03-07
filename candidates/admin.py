from django.contrib import admin
from .models import Candidate

# Register your models here.
@admin.register(Candidate)
class CandidateAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'contact_number', 'education', 'graduation_year', 'experience', 'created_at']
    list_filter = ['graduation_year', 'experience', 'created_at']
    search_fields = ['full_name', 'skills', 'education', 'contact_number']
    readonly_fields = ['created_at', 'updated_at']
    ordering = ['-created_at']

    fieldsets = (
        ('Personal Information', {
            'fields': ('full_name', 'dob', 'contact_number', 'address')
        }),
        ('Education & Experience', {
            'fields': ('education', 'graduation_year', 'experience', 'skills')
        }),
        ('Resume', {
            'fields': ('resume',)
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
