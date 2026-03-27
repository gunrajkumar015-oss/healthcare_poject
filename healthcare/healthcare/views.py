from django.shortcuts import render,redirect
from userdata.models import Doctor, Appointment,Profile,ProfileForm
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from django.contrib.auth import login,authenticate,logout
from django.shortcuts import get_object_or_404
from django.contrib.auth.decorators import user_passes_test
from django.core.mail import send_mail
from django.conf import settings
from django.utils import timezone
from django.contrib import messages
from django.db.models import Q 


def home(request):
    return render(request,"home.html")

def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            Profile.objects.create(user=user)
            
            login(request, user)
            messages.success(request, "Registration successful! Welcome to HealthAssist.")
            return redirect('home')
        else:
            messages.error(request, "Unsuccessful registration. Invalid information.")
    else:
        form = UserCreationForm()
    return render(request, 'signup.html', {'form': form})

def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.info(request, f"You are now logged in as {username}.")
                return redirect("home")
            else:
                messages.error(request, "Invalid username or password.")
        else:
            messages.error(request, "Invalid username or password.")
    
    form = AuthenticationForm()
    return render(request, "login.html", {"form": form})

def logout_view(request):
    logout(request)
    messages.info(request, "You have successfully logged out.")
    return redirect("home")


@login_required
def complete_appointment(request, appointment_id):
   
    appointment = get_object_or_404(Appointment, id=appointment_id)
    appointment.status = 'Completed'
    appointment.save()
    return redirect('my_appointments')

@login_required
def profile_view(request):
   
    profile, created = Profile.objects.get_or_create(user=request.user)
    return render(request, 'profile.html', {'profile': profile})

@login_required
def book_appointment(request):
    if request.method == "POST":
       
        doctor_id = request.POST.get('doctor')
        doctor = Doctor.objects.get(id=doctor_id)
        
        Appointment.objects.create(
            patient=request.user,
            doctor=doctor,
            date=request.POST.get('date'),
            time_slot=request.POST.get('time'),
            symptoms=request.POST.get('symptoms')
        )
        return redirect('my_appointments')
        
    doctors = Doctor.objects.all()
    return render(request, 'book_appointment.html', {'doctors': doctors})




def doctor_list(request):
    query = request.GET.get('q')
    if query:
       
        doctors = Doctor.objects.filter(
            Q(name__icontains=query) | Q(specialty__icontains=query)
        )
    else:
        doctors = Doctor.objects.all()
    
    return render(request, 'doctors.html', {'doctors': doctors, 'query': query})


def analyze_symptoms(user_input):
    user_input = user_input.lower()
    
    
    data = {
        "flu": ["fever", "chills", "cough", "fatigue"],
        "allergy": ["sneezing", "itchy eyes", "runny nose"],
        "infection": ["inflammation", "high heat", "pus", "pain"],
    }
    
    results = []
    for condition, keywords in data.items():
        if any(word in user_input for word in keywords):
            results.append(condition.capitalize())
            
    if not results:
        return "General Consultation recommended."
    
    return f"Possible matches: {', '.join(results)}. Please consult a professional."


def chat_assistant(request):
    if request.method == "POST":
        user_message = request.POST.get('message')
        bot_response = analyze_symptoms(user_message)
        
        return JsonResponse({
            'reply': bot_response
        })
    return render(request, 'assistant.html')


@login_required
def edit_profile(request):
    profile, created = Profile.objects.get_or_create(user=request.user)
    
    if request.method == 'POST':
        form = ProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('profile')
    else:
        form = ProfileForm(instance=profile)
        
    return render(request, 'edit_profile.html', {'form': form})

@login_required
def my_appointments(request):
   
    appointments = Appointment.objects.filter(patient=request.user).order_by('-date')
    return render(request, 'my_appointments.html', {'appointments': appointments})

@login_required
def generate_medical_report(request):
    profile = Profile.objects.get(user=request.user)
    appointments = Appointment.objects.filter(patient=request.user).order_by('-date')
    
    context = {
        'profile': profile,
        'appointments': appointments,
        'report_date': timezone.now().date().today()
    }
    return render(request, 'medical_report.html', context)


@user_passes_test(lambda u: u.is_staff)
def add_prescription(request, appointment_id):
    appointment = get_object_or_404(Appointment, id=appointment_id)
    
    if request.method == "POST":
        content = request.POST.get('prescription')
        appointment.prescription = content
        appointment.status = 'Completed'
        appointment.save()

        
        subject = f"Prescription Ready: Appointment with Dr. {appointment.doctor.name}"
        message = (
            f"Hello {appointment.patient.first_name},\n\n"
            f"Your prescription has been updated for your visit on {appointment.date}.\n"
            f"You can view it now by logging into your HealthAssist profile.\n\n"
            f"Stay healthy!\nHealthAssist Team"
        )
        recipient_list = [appointment.patient.email]
        
        try:
            send_mail(subject, message, settings.EMAIL_HOST_USER, recipient_list)
        except Exception as e:
            print(f"Error sending email: {e}")

        return redirect('my_appointments')
        
    return render(request, 'add_prescription.html', {'appointment': appointment})


@user_passes_test(lambda u: u.is_staff)
def admin_dashboard(request):
    context = {
      
        'total_appointments': Appointment.objects.count(),
        'pending_appointments': Appointment.objects.filter(status='Pending').count(),
        'doctors': Doctor.objects.all(),
    }
    return render(request, 'admin_dashboard.html', context)
