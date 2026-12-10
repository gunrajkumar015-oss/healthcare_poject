# HealthAssist — Django Healthcare Management System

HealthAssist is a Django-based healthcare platform that helps patients discover doctors, schedule appointments, manage health profiles, maintain medical records, and use a basic symptom assistant.

## Features

- **User registration and login** using Django authentication
- **Doctor directory** with name and specialty search
- **Appointment booking** with date, time, symptoms, and prescription tracking
- **Patient profile** with age, blood group, allergies, and emergency contact
- **Medical report generation**
- **Keyword-based symptom checker**
- **Staff-only admin dashboard**
- **Prescription management** with optional email notifications
- **Responsive Bootstrap interface**
- **Django admin integration**

## Technology Stack

- **Backend:** Python, Django 5.2
- **Database:** SQLite
- **Frontend:** HTML, CSS, Bootstrap, JavaScript
- **Authentication:** Django authentication system
- **Email:** SMTP email backend
- **Deployment options:** Django development server or WSGI-compatible hosting

## System Architecture

```text
Browser
   │
   ▼
Django URLs
   │
   ▼
Project Views
   │
   ├── Authentication
   ├── Doctor Search
   ├── Appointment Management
   ├── Health Profiles
   ├── Symptom Assistant
   └── Prescription Management
   │
   ▼
Django Models
   │
   ▼
SQLite Database
```

## Database Models

### Doctor

Stores doctor information.

- Name
- Medical specialty
- Professional biography

### Appointment

Links a patient to a doctor and records appointment information.

- Patient
- Doctor
- Appointment date
- Time slot
- Symptoms
- Current status
- Creation date
- Prescription

### Profile

Stores each patient's additional health information.

- Age
- Blood group
- Allergies
- Emergency contact
- Associated Django user

## Application Routes

| Route | Name | Description |
|---|---|---|
| `/` | `home` | Homepage |
| `/signup/` | `signup` | Create a patient account |
| `/login/` | `login` | Log in |
| `/logout/` | `logout` | Log out |
| `/doctor_list/` | `doctor_list` | Search and view doctors |
| `/book-appointment/` | `book_appointment` | Book an appointment |
| `/profile/` | `profile` | View health profile |
| `/profile/edit/` | `edit_profile` | Edit health profile |
| `/my-appointments/` | `my_appointments` | View patient appointments |
| `/profile/report/` | `medical_report` | Generate medical report |
| `/chat-assistant/` | `chat_assistant` | Symptom assistant |
| `/admin_dashboard/` | — | Staff dashboard |
| `/add_prescription/<id>/` | `add_prescription` | Add appointment prescription |
| `/admin/` | — | Django administration |

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/gunrajkumar015-oss/healthcare_poject.git
cd healthcare_poject
```

### 2. Enter the Django project directory

```bash
cd healthcare
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows**

```bash
venv\Scripts\activate
```

**macOS/Linux**

```bash
source venv/bin/activate
```

### 4. Install Django

```bash
pip install django
```

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Create an administrator account

```bash
python manage.py createsuperuser
```

### 7. Run the development server

```bash
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000/
```

## Email Configuration

Before production use, update the email settings in `healthcare/healthcare/settings.py`:

```python
EMAIL_HOST = "smtp.gmail.com"
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = "your-email@gmail.com"
EMAIL_HOST_PASSWORD = "your-app-password"
```

Move credentials to environment variables instead of storing them directly in source code.

## Usage

1. Register for a patient account.
2. Sign in and open **My Profile**.
3. Add age, blood group, allergies, and emergency contact.
4. Browse or search for a doctor.
5. Book an appointment using a date, time, and symptom description.
6. Track appointments under **Appointments**.
7. Open the medical report page to review profile and appointment history.
8. Use the symptom assistant for general keyword guidance.
9. Staff users can open the dashboard and add prescriptions.

## Symptom Assistant

The assistant currently checks text against predefined keywords:

- Fever, chills, cough, fatigue → possible flu
- Sneezing, itchy eyes, runny nose → possible allergy
- Inflammation, high heat, pus, pain → possible infection
- Unknown symptoms → general consultation recommendation

> The assistant is educational and does not provide medical diagnosis.

## Security Recommendations

The current settings contain development credentials and configuration that must not be used in production.

- Replace `SECRET_KEY`
- Set `DEBUG = False`
- Configure `ALLOWED_HOSTS`
- Store email credentials using environment variables
- Use PostgreSQL or another production database
- Restrict staff and admin permissions
- Add appointment ownership and status validation
- Implement HTTPS
- Add CSRF and input validation checks
- Add automated tests
- Add a `requirements.txt` or `pyproject.toml`
- Do not expose medical information in unauthenticated pages
- Replace the rule-based symptom checker with an externally reviewed medical service if clinical use is intended

## Project Structure

```text
healthcare_poject/
├── README.md
├── .gitignore
├── .gitattributes
└── healthcare/
    ├── manage.py
    ├── db.sqlite3
    ├── healthcare/
    │   ├── settings.py
    │   ├── urls.py
    │   ├── views.py
    │   ├── asgi.py
    │   └── wsgi.py
    ├── userdata/
    │   ├── admin.py
    │   ├── apps.py
    │   ├── models.py
    │   ├── tests.py
    │   └── migrations/
    └── templates/
        ├── base.html
        ├── home.html
        ├── signup.html
        ├── login.html
        ├── profile.html
        ├── edit_profile.html
        ├── doctors.html
        ├── book_appointment.html
        ├── my_appointments.html
        ├── medical_report.html
        ├── assistant.html
        ├── admin_dashboard.html
        └── add_prescription.html
```

## Disclaimer

HealthAssist is an educational project. Its symptom assistant and medical report features do not replace advice from licensed healthcare professionals.
