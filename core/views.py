from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets, permissions
from .models import Patient, Medecin, Rdv, Stock
from .serializers import PatientSerializer, MedecinSerializer, RdvSerializer,StockSerializer
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from django.db.models import Count, F
from datetime import datetime, timedelta
from .models import Patient, Rdv, Stock

@api_view(['GET'])
@permission_classes([IsAuthenticatedOrReadOnly])
def stats_summary(request):
    now = datetime.now()
    data = {
        "patients": Patient.objects.count(),
        "rdv_24h": Rdv.objects.filter(date_heure__gte=now,
                                      date_heure__lte=now+timedelta(hours=24)).count(),
        "stocks_critiques": Stock.objects.filter(qte__lt=F('seuil_alerte')).count()
    }
    return Response(data)

@api_view(['GET'])
@permission_classes([IsAuthenticatedOrReadOnly])
def stats_rdv_7d(request):
    # renvoie les RDV par jour sur 7 jours glissants
    today = datetime.now().date()
    labels, values = [], []
    for i in range(7):
        d = today + timedelta(days=i)
        n = Rdv.objects.filter(date_heure__date=d).count()
        labels.append(d.strftime("%d/%m"))
        values.append(n)
    return Response({"labels": labels, "values": values})

@api_view(['GET'])
@permission_classes([IsAuthenticatedOrReadOnly])
def stats_stock_levels(request):
    # top 8 produits par écart au seuil (utile pour un bar chart)
    items = (Stock.objects
             .annotate(delta=F('qte')-F('seuil_alerte'))
             .order_by('delta')[:8]
             .values('produit','qte','seuil_alerte','delta'))
    return Response(list(items))






class PatientViewSet(viewsets.ModelViewSet):
    queryset = Patient.objects.all().order_by('-created_at')
    serializer_class = PatientSerializer
    permission_classes = [permissions.AllowAny]

class MedecinViewSet(viewsets.ModelViewSet):
    queryset = Medecin.objects.all()
    serializer_class = MedecinSerializer
    permission_classes = [permissions.AllowAny]

class RdvViewSet(viewsets.ModelViewSet):
    queryset = Rdv.objects.all().order_by('-date_heure')
    serializer_class = RdvSerializer
    permission_classes = [permissions.AllowAny]

class StockViewSet(viewsets.ModelViewSet):
    queryset = Stock.objects.all().order_by('produit')
    serializer_class = StockSerializer
    permission_classes = [permissions.AllowAny]

