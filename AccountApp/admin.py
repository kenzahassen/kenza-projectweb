from django.contrib import admin
from .models import Doctor, Patient, Speciality, User
from AppointmentApp.models import Appointment

# Register your models here.
admin.site.register(User)
admin.site.register(Patient)

class AppointmentStacked(admin.StackedInline):
    model = Appointment
    extra = 1
class DoctorPersoClass(admin.ModelAdmin):
    inlines = [AppointmentStacked,] #affichage de formulaire dans un autre formulaire
  
admin.site.register(Doctor, DoctorPersoClass)
admin.site.register(Speciality)  