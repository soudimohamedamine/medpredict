"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path , include
from rest_framework.routers import DefaultRouter
from core.views import PatientViewSet, MedecinViewSet, RdvViewSet, StockViewSet
from django.shortcuts import render
from datetime import datetime, timedelta
from core.models import Patient, Rdv, Stock
from django.db.models import F
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from core.views import stats_summary, stats_rdv_7d, stats_stock_levels


def home(request):
    now=datetime.now()
    stats={"patients":Patient.objects.count(),
    "rdv_24h":Rdv.objects.filter(date_heure_lte=now+timedelta(hours=24)).count(),
    "stocks_critiques":Stock.ojects.filter(qte_lt=F('seuil_alerte')).count()}
    return render(request,"home.html",{"stats":stats})





router = DefaultRouter()
router.register('patients', PatientViewSet)
router.register('medecins', MedecinViewSet)
router.register('rdv', RdvViewSet)
router.register('stocks', StockViewSet)

urlpatterns = [path('',home),path('api/stats/summary/',stats_summary),path('api/stats/rdv_7d',stats_rdv_7d),path('api/stats/stocks/',stats_stock_levels),
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),path('api/auth/token/',TokenObtainPairView.as_view()),path('api/auth/token/refresh/',TokenRefreshView.as_view())]








