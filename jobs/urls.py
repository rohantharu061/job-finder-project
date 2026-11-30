from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('jobs/', views.JobListView.as_view(), name='job_list'),
    path('jobs/<int:pk>/', views.JobDetailView.as_view(), name='job_detail'),
    path('manage/jobs/', views.employer_jobs, name='employer_jobs'),
    path('manage/jobs/new/', views.JobCreateView.as_view(), name='job_create'),
    path('manage/jobs/<int:pk>/edit/', views.JobUpdateView.as_view(), name='job_update'),
    path('manage/jobs/<int:pk>/delete/', views.JobDeleteView.as_view(), name='job_delete'),
]