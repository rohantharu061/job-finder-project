from django.shortcuts import render
from django.contrib import messages
from django.db.models import Q, Count
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from accounts.permissions import EmployerRequiredMixin, role_required
from applications.models import Application
from .forms import JobForm
from .models import Job

# Create your views here.
def home(request):
    latest_jobs = Job.objects.filter(is_active=True).select_related('company')[:6]
    return render(request, 'home.html', {'latest_jobs': latest_jobs})


class JobListView(ListView):
    model = Job
    template_name = 'jobs/job_list.html'
    paginate_by = 9

    def get_queryset(self):
        qs = Job.objects.filter(is_active=True).select_related('company')
        q = self.request.GET.get('q', '').strip()
        job_type = self.request.GET.get('type', '').strip()
        location = self.request.GET.get('location', '').strip()
        if q:
            qs = qs.filter(Q(title__icontains=q) | Q(description__icontains=q)
                           | Q(company__company_name__icontains=q))
        if job_type:
            qs = qs.filter(job_type=job_type)
        if location:
            qs = qs.filter(location__icontains=location)
        return qs


class JobDetailView(DetailView):
    model = Job
    template_name = 'jobs/job_detail.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        user = self.request.user
        ctx['already_applied'] = (
            user.is_authenticated and user.role == 'student' and
            Application.objects.filter(job=self.object, student__user=user).exists()
        )
        return ctx


# ---------- Employer CRUD ----------

class OwnJobsMixin(EmployerRequiredMixin):
    """Employers can only touch their own jobs."""
    def get_queryset(self):
        return Job.objects.filter(company=self.request.user.company_profile)


class JobCreateView(EmployerRequiredMixin, CreateView):
    model = Job
    form_class = JobForm
    template_name = 'jobs/job_form.html'
    success_url = reverse_lazy('employer_jobs')
    extra_context = {'title': 'Post a Job or Internship', 'button': 'Publish'}

    def form_valid(self, form):
        form.instance.company = self.request.user.company_profile
        messages.success(self.request, 'Job posted successfully.')
        return super().form_valid(form)


class JobUpdateView(OwnJobsMixin, UpdateView):
    form_class = JobForm
    template_name = 'jobs/job_form.html'
    success_url = reverse_lazy('employer_jobs')
    extra_context = {'title': 'Edit Job', 'button': 'Update'}


class JobDeleteView(OwnJobsMixin, DeleteView):
    template_name = 'jobs/job_confirm_delete.html'
    success_url = reverse_lazy('employer_jobs')

    def form_valid(self, form):
        messages.success(self.request, 'Job deleted.')
        return super().form_valid(form)


@role_required('employer')
def employer_jobs(request):
    jobs = (Job.objects.filter(company=request.user.company_profile)
            .annotate(applicant_count=Count('applications')))
    return render(request, 'dashboard/employer_jobs.html', {'jobs': jobs})

def job_list(request):
    return render(request, 'jobs/job_list.html')
def job_detail(request, job_id):
    return render(request, 'jobs/job_detail.html', {'job_id': job_id})
def job_form(request):
    return render(request, 'jobs/job_form.html')
def job_confirm_delete(request, job_id):
    return render(request, 'jobs/job_confirm_delete.html', {'job_id': job_id})


