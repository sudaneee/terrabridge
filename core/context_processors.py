from .models import SiteSettings, ThemeSettings, SEOSettings, SocialLinks, NavigationMenu, Announcement, ImpactStatistic


def site_settings(request):
    settings_obj = SiteSettings.objects.filter(is_active=True).first()
    theme = ThemeSettings.objects.filter(is_active=True).first()
    seo = SEOSettings.objects.filter(is_active=True).first()
    social_links = SocialLinks.objects.filter(is_active=True).order_by('order')
    announcements = Announcement.objects.filter(is_active=True, show_on_homepage=True)

    return {
        'site_settings': settings_obj,
        'theme_settings': theme,
        'seo_settings': seo,
        'social_links': social_links,
        'site_announcements': announcements,
    }


def navigation(request):
    nav_items = NavigationMenu.objects.filter(
        is_active=True, parent__isnull=True
    ).prefetch_related('children').order_by('order')
    return {'nav_items': nav_items}


def global_stats(request):
    stats = ImpactStatistic.objects.filter(is_active=True).order_by('order')
    unread_count = 0
    if request.user.is_authenticated:
        from communications.models import Notification
        unread_count = Notification.objects.filter(
            user=request.user, is_read=False
        ).count()
    return {
        'global_stats': stats,
        'unread_notifications': unread_count,
    }
