from django.urls import path
from . import views

urlpatterns = [
    path('', views.imc_view, name='imc'),
]