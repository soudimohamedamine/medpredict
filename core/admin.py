

# Register your models here.
from django.contrib import admin
from .models import Patient, Medecin ,Rdv , Stock
admin.site.register([Patient,Medecin,Rdv,Stock])