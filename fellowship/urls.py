from django.urls import path
from . import views

app_name = 'fellowship'

urlpatterns = [
    path('', views.fellowship_home, name='home'),
    path('apply/', views.apply_step1, name='apply'),
    path('apply/step2/', views.apply_step2, name='apply_step2'),
    path('apply/step3/', views.apply_step3, name='apply_step3'),
    path('apply/step4/', views.apply_step4, name='apply_step4'),
    path('apply/review/', views.apply_review, name='apply_review'),
    path('apply/submit/', views.apply_submit, name='apply_submit'),
    path('my-application/', views.my_application, name='my_application'),
    path('my-application/<str:tracking_id>/', views.application_status, name='application_status'),
    path('programs/', views.programs_list, name='programs'),
    path('cohorts/', views.cohorts_list, name='cohorts'),
]
