from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, StudentProfile, CompanyProfile


class RegisterForm(UserCreationForm):
    role = forms.ChoiceField(
        choices=User.Role.choices, widget=forms.RadioSelect, initial=User.Role.STUDENT,
        label='I am a'
    )
    name = forms.CharField(max_length=150, label='Full name / Company name')
    email = forms.EmailField()

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'email')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.role = self.cleaned_data['role']
        if commit:
            user.save()
            name = self.cleaned_data['name']
            if user.role == User.Role.EMPLOYER:
                CompanyProfile.objects.create(user=user, company_name=name)
            else:
                StudentProfile.objects.create(user=user, full_name=name)
        return user


class StudentProfileForm(forms.ModelForm):
    class Meta:
        model = StudentProfile
        fields = ['full_name', 'phone', 'university', 'skills', 'cv']


class CompanyProfileForm(forms.ModelForm):
    class Meta:
        model = CompanyProfile
        fields = ['company_name', 'website', 'description', 'logo']