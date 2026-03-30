from django.urls import path
from . import views

app_name = 'agenda'

urlpatterns = [
    path('', views.agenda_list, name='lista'),
    path('filtrada/', views.agenda_filtrada, name='filtrada'),
]
