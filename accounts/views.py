from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.shortcuts import render, redirect
from django.urls import reverse

from .forms import RegisterForm, StudentProfileForm, CompanyProfileForm
from .models import StudentProfile, CompanyProfile


# Create your views here.
def base(request):
    return render(request, 'base.html')
def home(request):
    return render(request, 'home.html')
def navbar(request):
    return render(request, 'partial_navbar.html')
def footer(request):
    return render(request, 'partial_footer.html')   
def job_card(request):
    return render(request, 'partial_job_card.html')

# for account-related views, you can create separate views for login, register, and student profile. Here are the implementations:

class RoleLoginView(LoginView):
    template_name = 'accounts/login.html'
    redirect_authenticated_user = True

    def get_success_url(self):
        next_url = self.get_redirect_url()
        if next_url:
            return next_url
        if self.request.user.role == 'employer':
            return reverse('employer_dashboard')
        return reverse('home')


def register(request):
    if request.user.is_authenticated:
        return redirect('home')
    form = RegisterForm(request.POST or None)
    if form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, 'Welcome! Your account has been created.')
        return redirect('employer_dashboard' if user.role == 'employer' else 'profile')
    return render(request, 'form_page.html',
                  {'form': form, 'title': 'Create your account', 'button': 'Sign Up'})


@login_required
def profile(request):
    if request.user.role == 'employer':
        instance, _ = CompanyProfile.objects.get_or_create(
            user=request.user, defaults={'company_name': request.user.username})
        form_class = CompanyProfileForm
    else:
        instance, _ = StudentProfile.objects.get_or_create(
            user=request.user, defaults={'full_name': request.user.username})
        form_class = StudentProfileForm

    form = form_class(request.POST or None, request.FILES or None, instance=instance)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Profile updated.')
        return redirect('profile')
    return render(request, 'form_page.html', {'form': form, 'title': 'My Profile'})





