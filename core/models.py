from django.db import models
from ckeditor.fields import RichTextField


class SiteSettings(models.Model):
    site_name = models.CharField(max_length=200, default='Terrabridge African Youth Fellowship')
    site_tagline = models.CharField(max_length=300, default='Engineering Africa\'s Future')
    site_description = models.TextField(blank=True)
    site_logo = models.ImageField(upload_to='site/', null=True, blank=True)
    site_logo_white = models.ImageField(upload_to='site/', null=True, blank=True)
    site_favicon = models.ImageField(upload_to='site/', null=True, blank=True)
    contact_email = models.EmailField(default='info@terrabridge.org')
    contact_phone = models.CharField(max_length=30, blank=True)
    contact_phone_2 = models.CharField(max_length=30, blank=True)
    contact_address = models.TextField(blank=True)
    contact_city = models.CharField(max_length=100, blank=True)
    contact_country = models.CharField(max_length=100, default='Nigeria')
    google_maps_embed = models.TextField(blank=True)
    footer_about = RichTextField(blank=True)
    copyright_text = models.CharField(max_length=200, default='© 2024 Terrabridge African Youth Fellowship. All Rights Reserved.')
    is_active = models.BooleanField(default=True)
    maintenance_mode = models.BooleanField(default=False)
    maintenance_message = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Site Settings'
        verbose_name_plural = 'Site Settings'

    def __str__(self):
        return self.site_name

    @classmethod
    def get_settings(cls):
        return cls.objects.filter(is_active=True).first()


class ThemeSettings(models.Model):
    primary_color = models.CharField(max_length=10, default='#0B6E4F')
    secondary_color = models.CharField(max_length=10, default='#1F2937')
    accent_color = models.CharField(max_length=10, default='#D4A017')
    light_bg = models.CharField(max_length=10, default='#F8F5F0')
    dark_bg = models.CharField(max_length=10, default='#111827')
    text_primary = models.CharField(max_length=10, default='#1F2937')
    text_secondary = models.CharField(max_length=10, default='#6B7280')
    font_heading = models.CharField(max_length=100, default='Playfair Display')
    font_body = models.CharField(max_length=100, default='Inter')
    custom_css = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Theme Settings'
        verbose_name_plural = 'Theme Settings'

    def __str__(self):
        return f"Theme: {self.primary_color}"

    @classmethod
    def get_theme(cls):
        return cls.objects.filter(is_active=True).first()


class SEOSettings(models.Model):
    meta_title = models.CharField(max_length=200, blank=True)
    meta_description = models.TextField(blank=True)
    meta_keywords = models.TextField(blank=True)
    og_title = models.CharField(max_length=200, blank=True)
    og_description = models.TextField(blank=True)
    og_image = models.ImageField(upload_to='seo/', null=True, blank=True)
    twitter_card = models.CharField(max_length=50, default='summary_large_image')
    twitter_site = models.CharField(max_length=100, blank=True)
    google_analytics_id = models.CharField(max_length=50, blank=True)
    google_tag_manager_id = models.CharField(max_length=50, blank=True)
    robots_txt = models.TextField(default='User-agent: *\nAllow: /')
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'SEO Settings'
        verbose_name_plural = 'SEO Settings'

    def __str__(self):
        return self.meta_title or 'SEO Settings'


class SocialLinks(models.Model):
    platform = models.CharField(max_length=50)
    url = models.URLField()
    icon_class = models.CharField(max_length=100, blank=True)
    svg_icon = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Social Link'
        verbose_name_plural = 'Social Links'
        ordering = ['order']

    def __str__(self):
        return self.platform


class NavigationMenu(models.Model):
    name = models.CharField(max_length=100)
    url = models.CharField(max_length=200)
    parent = models.ForeignKey('self', null=True, blank=True, on_delete=models.SET_NULL, related_name='children')
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    open_new_tab = models.BooleanField(default=False)
    requires_auth = models.BooleanField(default=False)

    class Meta:
        verbose_name = 'Navigation Menu'
        verbose_name_plural = 'Navigation Menus'
        ordering = ['order']

    def __str__(self):
        return self.name


class Announcement(models.Model):
    TYPE_CHOICES = [
        ('info', 'Info'),
        ('success', 'Success'),
        ('warning', 'Warning'),
        ('danger', 'Danger'),
    ]
    title = models.CharField(max_length=200)
    message = models.TextField()
    type = models.CharField(max_length=20, choices=TYPE_CHOICES, default='info')
    is_active = models.BooleanField(default=True)
    show_on_homepage = models.BooleanField(default=True)
    start_date = models.DateTimeField(null=True, blank=True)
    end_date = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Announcement'
        verbose_name_plural = 'Announcements'
        ordering = ['-created_at']

    def __str__(self):
        return self.title


class ImpactStatistic(models.Model):
    label = models.CharField(max_length=100)
    value = models.CharField(max_length=50)
    suffix = models.CharField(max_length=20, blank=True, help_text='e.g. +, %, K')
    icon_svg = models.TextField(blank=True)
    description = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Impact Statistic'
        verbose_name_plural = 'Impact Statistics'
        ordering = ['order']

    def __str__(self):
        return f"{self.label}: {self.value}{self.suffix}"


class FAQ(models.Model):
    question = models.CharField(max_length=300)
    answer = RichTextField()
    category = models.CharField(max_length=100, blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'FAQ'
        verbose_name_plural = 'FAQs'
        ordering = ['order']

    def __str__(self):
        return self.question


class ContactMessage(models.Model):
    STATUS_CHOICES = [
        ('new', 'New'),
        ('read', 'Read'),
        ('replied', 'Replied'),
        ('closed', 'Closed'),
    ]
    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    subject = models.CharField(max_length=300)
    message = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Contact Message'
        verbose_name_plural = 'Contact Messages'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.subject}"


class NewsletterSubscriber(models.Model):
    email = models.EmailField(unique=True)
    name = models.CharField(max_length=200, blank=True)
    is_active = models.BooleanField(default=True)
    subscribed_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Newsletter Subscriber'
        verbose_name_plural = 'Newsletter Subscribers'
        ordering = ['-subscribed_at']

    def __str__(self):
        return self.email
