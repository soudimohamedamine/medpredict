

# Create your models here.
import uuid
from django.db import models


class Patient(models.Model):
     id=models.UUIDField(primary_key= True ,default=uuid.uuid4,editable=False)
     mrn=models.CharField(max_length =20 , unique= True,blank=True ,editable=True)
     nom=models.CharField(max_length=80)
     prenom=models.CharField(max_length=80)
     sexe=models.CharField(max_length=1,choices=[('M','M'),('F','F')])
     date_naissance=models.DateField()
     telephone=models.CharField(max_length=20, blank=True)
     created_at=models.DateTimeField(auto_now_add=True)

class Medecin(models.Model):
    nom=models.CharField(max_length=80)
    specialite= models.CharField(max_length=80,blank=True)

class Rdv(models.Model):
    patient= models.ForeignKey(Patient , on_delete=models.CASCADE)
    medecin= models.ForeignKey(Medecin , on_delete=models.PROTECT)
    service= models.CharField(max_length=60)
    date_heure=models.DateTimeField()
    statut=models.CharField(max_length=12,default='confirmé')

class Stock(models.Model):
    code=models.CharField(max_length=32,unique=True)
    produit= models.CharField(max_length=120)
    qte=models.IntegerField(default=0)
    seuil_alerte=models.IntegerField(default=10)