from django.urls import path

from secondApp.views import saludo
from . import views

urlpatterns = [
    path("saludo/", views.saludo)
]