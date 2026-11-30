
from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone

from accounts.permissions import role_required
from jobs.models import Job
from .emails import notify_employer_new_application, notify_student_status_change
from .forms import ApplicationForm
from .models import Application


# Create your views here.

@role_required('student')
def apply(request, pk):
    job = get_object_or_404(Job, pk=pk, is_active=True)
    student = request.user.student_profile

    if Application.objects.filter(job=job, student=student).exists():
        messages.info(request, 'You have already applied for this position.')
        return redirect('job_detail', pk=job.pk)
    if job.deadline < timezone.localdate():
        messages.error(request, 'The deadline for this position has passed.')
        return redirect('job_detail', pk=job.pk)
    if not student.cv:
        messages.warning(request, 'Please upload your CV before applying.')
        return redirect('profile')

    form = ApplicationForm(request.POST or None)
    if form.is_valid():
        application = form.save(commit=False)
        application.job = job
        application.student = student
        application.save()
        notify_employer_new_application(application)
        messages.success(request, 'Application submitted!')
        return redirect('my_applications')

    return render(request, 'form_page.html',
                  {'form': form, 'title': f'Apply: {job.title}', 'button': 'Submit Application'})


@role_required('student')
def my_applications(request):
    applications = (Application.objects
                    .filter(student=request.user.student_profile)
                    .select_related('job', 'job__company')
                    .order_by('-applied_at'))
    return render(request, 'applications/my_applications.html', {'applications': applications})


@role_required('employer')
def applicants(request, pk):
    job = get_object_or_404(Job, pk=pk, company=request.user.company_profile)

    if request.method == 'POST':
        application = get_object_or_404(Application, pk=request.POST.get('app_id'), job=job)
        new_status = request.POST.get('status')
        if new_status in Application.Status.values and new_status != application.status:
            application.status = new_status
            application.save(update_fields=['status'])
            notify_student_status_change(application)
            messages.success(request, 'Status updated and the student was notified.')
        return redirect('applicants', pk=job.pk)

    applications = job.applications.select_related('student', 'student__user')
    return render(request, 'dashboard/applicants.html', {
        'job': job,
        'applications': applications,
        'status_choices': Application.Status.choices,
    })
    
  
