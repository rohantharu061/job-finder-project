from django.db import models
from django.urls import reverse
from django.utils import timezone
from accounts.models import CompanyProfile

# Create your models here.


class Job(models.Model):
    class JobType(models.TextChoices):
        JOB = 'job', 'Job'
        INTERNSHIP = 'internship', 'Internship'

    company = models.ForeignKey(CompanyProfile, on_delete=models.CASCADE, related_name='jobs')
    title = models.CharField(max_length=200)
    job_type = models.CharField(max_length=12, choices=JobType.choices, default=JobType.JOB)
    description = models.TextField()
    location = models.CharField(max_length=150)
    salary = models.CharField(max_length=100, blank=True)
    deadline = models.DateField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['is_active', 'job_type']),
            models.Index(fields=['location']),
        ]

    def __str__(self):
        return f'{self.title} at {self.company.company_name}'

    def get_absolute_url(self):
        return reverse('job_detail', args=[self.pk])

    @property
    def is_expired(self):
        return self.deadline < timezone.localdate()
