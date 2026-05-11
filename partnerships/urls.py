from django.urls import path
from . import views

app_name = 'partnerships'

urlpatterns = [
    path('', views.partners_home, name='home'),
    path('sponsorship/', views.sponsorship, name='sponsorship'),
]
