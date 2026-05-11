from django.contrib import admin
from django.utils.html import format_html
from .models import (
    HeroSection, AboutSection, VisionMission, CoreValue,
    TeamMember, NewsArticle, Event, Testimonial,
    GalleryImage, DonationTier
)


@admin.register(HeroSection)
class HeroSectionAdmin(admin.ModelAdmin):
    list_display = ['title', 'order', 'is_active']
    list_editable = ['order', 'is_active']


@admin.register(AboutSection)
class AboutSectionAdmin(admin.ModelAdmin):
    list_display = ['title', 'is_active', 'updated_at']


@admin.register(VisionMission)
class VisionMissionAdmin(admin.ModelAdmin):
    list_display = ['vision_title', 'mission_title', 'is_active']


@admin.register(CoreValue)
class CoreValueAdmin(admin.ModelAdmin):
    list_display = ['title', 'order', 'is_active']
    list_editable = ['order', 'is_active']


@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ['name', 'title', 'category', 'order', 'is_active', 'is_featured', 'photo_preview']
    list_editable = ['order', 'is_active', 'is_featured']
    list_filter = ['category', 'is_active']
    search_fields = ['name', 'title']

    def photo_preview(self, obj):
        if obj.photo:
            return format_html('<img src="{}" height="40" style="border-radius:50%"/>', obj.photo.url)
        return '-'
    photo_preview.short_description = 'Photo'


@admin.register(NewsArticle)
class NewsArticleAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'author', 'status', 'is_featured', 'views_count', 'published_at']
    list_filter = ['status', 'category', 'is_featured']
    search_fields = ['title', 'content']
    list_editable = ['status', 'is_featured']
    prepopulated_fields = {'slug': ('title',)}
    date_hierarchy = 'published_at'
    raw_id_fields = ['author']


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ['title', 'type', 'start_date', 'location', 'status', 'is_featured']
    list_filter = ['type', 'status', 'is_featured']
    search_fields = ['title', 'description']
    prepopulated_fields = {'slug': ('title',)}
    date_hierarchy = 'start_date'


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ['name', 'organization', 'rating', 'is_featured', 'is_active', 'order']
    list_editable = ['is_featured', 'is_active', 'order']
    list_filter = ['is_featured', 'is_active', 'rating']


@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'is_featured', 'order', 'image_preview']
    list_editable = ['is_featured', 'order']
    list_filter = ['category', 'is_featured']

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" height="50"/>', obj.image.url)
        return '-'
    image_preview.short_description = 'Preview'


@admin.register(DonationTier)
class DonationTierAdmin(admin.ModelAdmin):
    list_display = ['name', 'amount', 'currency', 'is_featured', 'is_active', 'order']
    list_editable = ['is_featured', 'is_active', 'order']
