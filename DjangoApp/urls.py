from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.sitemaps.views import sitemap

admin.site.site_header = 'Terrabridge African Youth Fellowship'
admin.site.site_title = 'Terrabridge Admin'
admin.site.index_title = 'Platform Administration'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('website.urls', namespace='website')),
    path('accounts/', include('accounts.urls', namespace='accounts')),
    path('accounts/', include('allauth.urls')),
    path('fellowship/', include('fellowship.urls', namespace='fellowship')),
    path('research/', include('research.urls', namespace='research')),
    path('learning/', include('learning.urls', namespace='learning')),
    path('labs/', include('labs.urls', namespace='labs')),
    path('partners/', include('partnerships.urls', namespace='partnerships')),
    path('dashboard/', include('dashboard.urls', namespace='dashboard')),
    path('communications/', include('communications.urls', namespace='communications')),
    path('ckeditor/', include('ckeditor_uploader.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
