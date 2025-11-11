

# Create your models here.
import uuid
from django.db import models


from django.db.models.signals import post_save
from django.dispatch import receiver

class Patient(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    # Le MRN sera généré automatiquement après création
    mrn = models.CharField(max_length=20, unique=True, blank=True, editable=False)

    nom = models.CharField(max_length=80)
    prenom = models.CharField(max_length=80)
    sexe = models.CharField(max_length=1, choices=[('M','M'),('F','F')])
    date_naissance = models.DateField()
    telephone = models.CharField(max_length=20, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nom} {self.prenom}"

# --- Génération automatique du MRN après création ---
@receiver(post_save, sender=Patient)
def set_patient_mrn(sender, instance, created, **kwargs):
    # Si c'est un nouveau patient ET que le MRN est vide
    if created and not instance.mrn:
        # Format : P + ID numérique sur 6 chiffres (utilise l'auto-UUID hashé)
        # Astuce simple et unique : se baser sur le nombre total déjà créés ?
        # Pour rester déterministe et unique: on réutilise la PK auto-incrément ? Ici on a un UUID,
        # donc on génère un compteur basé sur l'ordre de création.
        # Plus simple et robuste: utiliser le nombre actuel d'objets.
        # Mais pour éviter collision, on formate sur la PK numérique si tu passes plus tard à AutoField.
        # Ici, on produit un MRN stable à partir des 8 premiers caractères de l'UUID :
        numeric = int(instance.id.int % 10**6) # 6 chiffres à partir de l'UUID
        instance.mrn = f"P{numeric:06d}"
        instance.save(update_fields=['mrn'])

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