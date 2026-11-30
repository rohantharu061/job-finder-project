from django.urls import path
from . import views

urlpatterns = [
    path('jobs/<int:pk>/apply/', views.apply, name='apply'),
    path('my-applications/', views.my_applications, name='my_applications'),
    path('manage/jobs/<int:pk>/applicants/', views.applicants, name='applicants'),
]