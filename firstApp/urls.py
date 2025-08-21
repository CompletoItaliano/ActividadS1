from django.urls import path
from firstApp.views import display
from firstApp.views import displayDateTime
from . import views

urlpatterns = [
    path("hola/", views.display),
    path("hora/", views.displayDateTime),
]