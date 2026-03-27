from django.db import models
from django.contrib.auth.models import User
from django import forms
# Create your models here.

class Doctor(models.Model):
    name = models.CharField(max_length=100)
    specialty = models.CharField(max_length=100)
    bio = models.TextField()

    def __str__(self):
        return f"Dr. {self.name} ({self.specialty})"



class Appointment(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Confirmed', 'Confirmed'),
        ('Completed', 'Completed'),
        ('Cancelled', 'Cancelled'),
    ]
    patient = models.ForeignKey(User, on_delete=models.CASCADE)
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    date = models.DateField()
    time_slot = models.TimeField()
    symptoms = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    prescription = models.TextField(blank=True, null=True, help_text="Doctor's advice and medication")
    status=models.CharField(max_length=20,default='pending')

    def __str__(self):
        return f"{self.patient.username} - {self.doctor.name} on {self.date}"


class SignUpForm(forms.ModelForm):
    # Defining fields with Bootstrap classes
    first_name = forms.CharField(widget=forms.TextInput(attrs={
        'class': 'form-control', 
        'placeholder': 'Enter First Name'
    }))
    last_name = forms.CharField(widget=forms.TextInput(attrs={
        'class': 'form-control', 
        'placeholder': 'Enter Last Name'
    }))
    email = forms.EmailField(widget=forms.EmailInput(attrs={
        'class': 'form-control', 
        'placeholder': 'Enter Email Address'
    }))

    class Meta:
        model = User
        # Order matters! This determines the order in the loop
        fields = ['first_name', 'last_name', 'email', 'username', 'password']  

class Profile(models.Model):
    BLOOD_GROUPS = [
        ('A+', 'A+'), ('A-', 'A-'), ('B+', 'B+'), ('B-', 'B-'),
        ('O+', 'O+'), ('O-', 'O-'), ('AB+', 'AB+'), ('AB-', 'AB-'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    age = models.IntegerField(null=True, blank=True)
    blood_group = models.CharField(max_length=3, choices=BLOOD_GROUPS)
    allergies = models.TextField(blank=True, help_text="e.g. Penicillin, Peanuts")
    emergency_contact = models.CharField(max_length=15, blank=True)

    def __str__(self):
        return f"{self.user.username}'s Health Profile" 

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['age', 'blood_group', 'allergies', 'emergency_contact']
        # We add Bootstrap classes to the fields here
        widgets = {
            'age': forms.NumberInput(attrs={'class': 'form-control'}),
            'blood_group': forms.Select(attrs={'class': 'form-control'}),
            'allergies': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'emergency_contact': forms.TextInput(attrs={'class': 'form-control'}),
        }
