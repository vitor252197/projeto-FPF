from django.urls import path
from . import views
urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("maquinas/nova/", views.machine_create, name="machine_create"),
    path("paradas-atipicas/nova/", views.atypical_create, name="atypical_create"),
    path("historico/", views.history, name="history"),
]
