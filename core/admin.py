from django.contrib import admin
from django.utils.html import format_html
from .models import (
    SiteSettings, ThemeSettings, SEOSettings, SocialLinks,
    NavigationMenu, Announcement, ImpactStatistic, FAQ,
    ContactMessage, NewsletterSubscriber
)


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    list_display = ['site_name', 'contact_email', 'is_active', 'maintenance_mode']
    fieldsets = (
        ('Basic Info', {'fields': ('site_name', 'site_tagline', 'site_description', 'is_active', 'maintenance_mode', 'maintenance_message')}),
        ('Logos & Media', {'fields': ('site_logo', 'site_logo_white', 'site_favicon'), 'classes': ('collapse',)}),
        ('Contact', {'fields': ('contact_email', 'contact_phone', 'contact_phone_2', 'contact_address', 'contact_city', 'contact_country', 'google_maps_embed'), 'classes': ('collapse',)}),
        ('Footer', {'fields': ('footer_about', 'copyright_text'), 'classes': ('collapse',)}),
    )

    def logo_preview(self, obj):
        if obj.site_logo:
            return format_html('<img src="{}" height="40"/>', obj.site_logo.url)
        return '-'
    logo_preview.short_description = 'Logo'


@admin.register(ThemeSettings)
class ThemeSettingsAdmin(admin.ModelAdmin):
    list_display = ['primary_color', 'accent_color', 'font_heading', 'is_active']


@admin.register(SEOSettings)
class SEOSettingsAdmin(admin.ModelAdmin):
    list_display = ['meta_title', 'twitter_site', 'is_active']


@admin.register(SocialLinks)
class SocialLinksAdmin(admin.ModelAdmin):
    list_display = ['platform', 'url', 'order', 'is_active']
    list_editable = ['order', 'is_active']


@admin.register(NavigationMenu)
class NavigationMenuAdmin(admin.ModelAdmin):
    list_display = ['name', 'url', 'parent', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    list_filter = ['parent']


@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = ['title', 'type', 'is_active', 'show_on_homepage', 'created_at']
    list_editable = ['is_active', 'show_on_homepage']
    list_filter = ['type', 'is_active']


@admin.register(ImpactStatistic)
class ImpactStatisticAdmin(admin.ModelAdmin):
    list_display = ['label', 'value', 'suffix', 'order', 'is_active']
    list_editable = ['order', 'is_active']


@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ['question', 'category', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    list_filter = ['category', 'is_active']
    search_fields = ['question', 'answer']


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'subject', 'status', 'created_at']
    list_filter = ['status']
    search_fields = ['name', 'email', 'subject']
    readonly_fields = ['name', 'email', 'phone', 'subject', 'message', 'ip_address', 'created_at']
    list_editable = ['status']


@admin.register(NewsletterSubscriber)
class NewsletterSubscriberAdmin(admin.ModelAdmin):
    list_display = ['email', 'name', 'is_active', 'subscribed_at']
    list_editable = ['is_active']
    search_fields = ['email', 'name']
