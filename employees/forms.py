from django import forms
from django.contrib.auth.models import User
from .models import Employee


# ─────────────────────────────────────────
# 1. Employee Form
# ─────────────────────────────────────────
class EmployeeForm(forms.ModelForm):

    DEPARTMENT_CHOICES = [
        ('', '-- Select Department --'),
        ('Python', 'Python'),
        ('Java', 'Java'),
        ('DBMS', 'DBMS'),
        ('Web Development', 'Web Development'),
        ('Data Science', 'Data Science'),
        ('DevOps', 'DevOps'),
    ]

    emp_department = forms.ChoiceField(
        choices=DEPARTMENT_CHOICES,
        widget=forms.Select(attrs={
            'class': 'form-control'
        })
    )

    class Meta:
        model = Employee
        fields = ['emp_name', 'emp_email', 'emp_mob', 'emp_loc', 'emp_department']
        widgets = {
            'emp_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Employee Name'
            }),
            'emp_email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Email'
            }),
            'emp_mob': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Mobile Number'
            }),
            'emp_loc': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Location'
            }),
        }


# ─────────────────────────────────────────
# 2. Signup Form
# ─────────────────────────────────────────
class SignupForm(forms.ModelForm):

    password  = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter Password'
        })
    )
    confirm_password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Confirm Password'
        })
    )

    class Meta:
        model = User
        fields = ['username', 'email', 'password']
        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Username'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Email'
            }),
        }

    # Password match validation
    def clean(self):
        cleaned_data     = super().clean()
        password         = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')

        if password and confirm_password:
            if password != confirm_password:
                raise forms.ValidationError("Passwords do not match!")

        return cleaned_data


# ─────────────────────────────────────────
# 3. Login Form
# ─────────────────────────────────────────
class LoginForm(forms.Form):

    username = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter Username'
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter Password'
        })
    )