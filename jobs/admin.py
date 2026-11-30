from django.contrib import admin
from .models import Job

# Register your models here.
@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ('title', 'company', 'job_type', 'location', 'deadline', 'is_active')
    list_filter = ('job_type', 'is_active', 'location')
    search_fields = ('title', 'company__company_name')