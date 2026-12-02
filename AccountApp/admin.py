from django.contrib import admin
from .models import Doctor, Patient, Speciality, User
from AppointmentApp.models import Appointment

# Register your models here.
admin.site.register(User)
admin.site.register(Patient)


# class AppointmentStacked(admin.TabularInline):
class AppointmentStacked(admin.StackedInline):
    model = Appointment
    extra = 1


class DoctorPersoClass(admin.ModelAdmin):
    inlines = [AppointmentStacked]  # affichage de formulaire dans un autre formulaire

    def save_model(self, request, obj, form, change):
        if not change:  # seulement à la création
            obj.set_password(obj.password)
        return super().save_model(request, obj, form, change)


admin.site.register(Doctor, DoctorPersoClass)
admin.site.register(Speciality)