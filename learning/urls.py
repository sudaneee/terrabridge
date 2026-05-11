from django.urls import path
from . import views

app_name = 'learning'

urlpatterns = [
    path('', views.courses_home, name='home'),
    path('courses/', views.courses_list, name='courses'),
    path('courses/<slug:slug>/', views.course_detail, name='course_detail'),
    path('courses/<slug:slug>/enroll/', views.enroll_course, name='enroll'),
    path('courses/<slug:course_slug>/lessons/<int:lesson_id>/', views.lesson_view, name='lesson'),
    path('my-courses/', views.my_courses, name='my_courses'),
    path('certificates/', views.my_certificates, name='certificates'),
]
