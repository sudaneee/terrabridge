from django.urls import path
from . import views

app_name = 'labs'

urlpatterns = [
    path('', views.labs_home, name='home'),
    path('<slug:slug>/', views.lab_detail, name='detail'),
    path('<slug:slug>/book/', views.book_lab, name='book'),
    path('my-bookings/', views.my_bookings, name='my_bookings'),
]
