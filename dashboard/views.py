from django.shortcuts import render
from accounts.permissions import role_required
from applications.models import Application

# Create your views here.
@role_required('employer')
def employer_dashboard(request):
    company = request.user.company_profile
    apps = Application.objects.filter(job__company=company)
    context = {
        'total_jobs': company.jobs.filter(is_active=True).count(),
        'total_applicants': apps.count(),
        'shortlisted': apps.filter(status=Application.Status.SHORTLISTED).count(),
        'pending': apps.filter(status=Application.Status.PENDING).count(),
        'recent_apps': apps.select_related('job', 'student').order_by('-applied_at')[:8],
    }
    return render(request, 'dashboard/employer_home.html', context)

def applicants(request):
    return render(request, 'dashboard/applicants.html')
def employer_base(request):
    return render(request, 'dashboard/employer_base.html')
def employer_home(request):
    return render(request, 'dashboard/employer_home.html')
def employer_jobs(request):
    return render(request, 'dashboard/employer_jobs.html')