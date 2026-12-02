from django.shortcuts import render
from django.http import HttpResponse
from .models import Speciality

# Create your views here.
def home(req, name):
    return HttpResponse(f"Hello {name}!!")


def listSpecialities(req):
    liste = Speciality.objects.all()
    return render(req, "accounts/liste.html",
                  {"specialities": liste})


def detailSpeciality(req, id):
    try:
        speciality = Speciality.objects.get(pk=id)
        liste_doc = speciality.doctors.all()
    except Speciality.DoesNotExist:
        return HttpResponse("Speciality not found")
    return render(req, "accounts/detail.html",
                  {"speciality": speciality, "doctors": liste_doc})