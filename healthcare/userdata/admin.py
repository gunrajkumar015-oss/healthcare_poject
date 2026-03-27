from django.contrib import admin
from .models import Doctor, Appointment, Profile
# Register your models here.


# This makes the admin list look more professional
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('name', 'specialty')
    search_fields = ('name', 'specialty')
  

class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('patient', 'doctor', 'date', 'status')
    list_filter = ('status', 'date', 'doctor')
    search_fields = ('patient__username', 'doctor__name')


admin.site.register(Doctor, DoctorAdmin)
admin.site.register(Appointment, AppointmentAdmin)
admin.site.register(Profile)