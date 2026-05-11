from django.urls import path
from . import views

app_name = 'website'

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('vision-mission/', views.vision_mission, name='vision_mission'),
    path('leadership/', views.leadership, name='leadership'),
    path('fellowship-program/', views.fellowship_overview, name='fellowship_overview'),
    path('research/', views.research_overview, name='research_overview'),
    path('laboratories/', views.laboratories_overview, name='laboratories_overview'),
    path('partners/', views.partners_page, name='partners'),
    path('news/', views.news_list, name='news_list'),
    path('news/<slug:slug>/', views.news_detail, name='news_detail'),
    path('events/', views.events_list, name='events_list'),
    path('events/<slug:slug>/', views.event_detail, name='event_detail'),
    path('gallery/', views.gallery, name='gallery'),
    path('contact/', views.contact, name='contact'),
    path('faq/', views.faq, name='faq'),
    path('donate/', views.donate, name='donate'),
    path('newsletter/subscribe/', views.newsletter_subscribe, name='newsletter_subscribe'),
    path('robots.txt', views.robots_txt, name='robots_txt'),
]
