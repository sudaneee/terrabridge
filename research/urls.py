from django.urls import path
from . import views

app_name = 'research'

urlpatterns = [
    path('', views.research_home, name='home'),
    path('publications/', views.publications_list, name='publications'),
    path('publications/<slug:slug>/', views.publication_detail, name='publication_detail'),
    path('projects/', views.projects_list, name='projects'),
    path('projects/<slug:slug>/', views.project_detail, name='project_detail'),
]
