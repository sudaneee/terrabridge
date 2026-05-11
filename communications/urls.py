from django.urls import path
from . import views

app_name = 'communications'

urlpatterns = [
    path('messages/', views.inbox, name='inbox'),
    path('messages/compose/', views.compose, name='compose'),
    path('messages/<int:pk>/', views.message_detail, name='message_detail'),
    path('forum/', views.forum_home, name='forum'),
    path('forum/<int:pk>/', views.thread_detail, name='thread_detail'),
    path('forum/new/', views.new_thread, name='new_thread'),
]
