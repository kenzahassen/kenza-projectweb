from django.urls import path
from .views import home, listSpecialities

urlpatterns = [
    path('home/<str:name>', home, name='homePage'),
    path('specialities/', listSpecialities, name='listSpecialities'),
]