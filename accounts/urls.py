from django import views
from django.urls import path
from django.contrib.auth.views import LogoutView
from accounts import views as ap1
from applications import views as ap2
from jobs import views as ap3
from dashboard import views as ap4

urlpatterns = [
    path('', ap1.home, name='home'),
    path('navbar/', ap1.navbar, name='partial_navbar'),
    path('footer/', ap1.footer, name='partial_footer'),
    path('job_card/', ap1.job_card, name='partial_job_card'),
    
    # for account-related views
    path('register/', ap1.register, name='register'),
    path('login/', ap1.RoleLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('profile/', ap1.profile, name='profile'),
    
    #for applications   
    path('apply/', ap2.apply, name='apply'),
    path('my_applications/', ap2.my_applications, name='my_applications'),
    
    # for jobs
    path('jobs/', ap3.job_list, name='job_list'),
    path('jobs/<int:job_id>/', ap3.job_detail, name='job_detail'),
    path('manage/jobs/', ap3.employer_jobs, name='employer_jobs'),
    path('manage/jobs/new/', ap3.JobCreateView.as_view(), name='job_create'),
    path('manage/jobs/<int:pk>/edit/', ap3.JobUpdateView.as_view(), name='job_update'),
    path('manage/jobs/<int:pk>/delete/', ap3.JobDeleteView.as_view(), name='job_delete'),
    
    # for dashboard
    path('applicants/', ap4.applicants, name='applicants'),
    path('employer_base/', ap4.employer_base, name='employer_base'),
    path('employer_home/', ap4.employer_home, name='employer_home'),
    path('employer_jobs/', ap4.employer_jobs, name='employer_jobs'),
    
]