from django.contrib.auth.models import AbstractUser
from django.core.validators import FileExtensionValidator, RegexValidator
from django.db import models



# Create your models here.


class User(AbstractUser):
    class Role(models.TextChoices):
        STUDENT = 'student', 'Student'
        EMPLOYER = 'employer', 'Employer'

    role = models.CharField(max_length=10, choices=Role.choices, default=Role.STUDENT)

    def __str__(self):
        return f'{self.username} ({self.get_role_display()})'


def cv_upload_path(instance, filename):
    return f'cvs/user_{instance.user_id}/{filename}'


def logo_upload_path(instance, filename):
    return f'logos/user_{instance.user_id}/{filename}'


class StudentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='student_profile')
    full_name = models.CharField(max_length=150)
    phone = models.CharField(
        max_length=20, blank=True,
        validators=[RegexValidator(r'^\+?[0-9\s\-]{7,20}$', 'Enter a valid phone number.')],
    )
    university = models.CharField(max_length=150, blank=True)
    skills = models.TextField(blank=True, help_text='Separate skills with commas.')
    cv = models.FileField(
        upload_to=cv_upload_path, blank=True,
        validators=[FileExtensionValidator(['pdf', 'doc', 'docx'])],
    )
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.full_name


class CompanyProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='company_profile')
    company_name = models.CharField(max_length=150)
    website = models.URLField(blank=True)
    description = models.TextField(blank=True)
    logo = models.ImageField(
        upload_to=logo_upload_path, blank=True,
        validators=[FileExtensionValidator(['jpg', 'jpeg', 'png', 'webp'])],
    )
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = 'company profiles'

    def __str__(self):
        return self.company_name


