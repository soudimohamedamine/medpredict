from rest_framework import serializers
from .models import Patient ,Medecin, Rdv, Stock

class PatientSerializer(serializers.ModelSerializer):
    class Meta: model = Patient; fields="__all__"

class MedecinSerializer(serializers.ModelSerializer):
    class Meta: model = Medecin; fields="__all__"

class RdvSerializer(serializers.ModelSerializer):
    class Meta: model = Rdv; fields="__all__"

class StockSerializer(serializers.ModelSerializer):
    class Meta: model = Stock; fields="__all__"
