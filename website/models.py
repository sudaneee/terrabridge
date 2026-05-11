from django.db import models
from django.utils.text import slugify
from ckeditor.fields import RichTextField
from ckeditor_uploader.fields import RichTextUploadingField


class HeroSection(models.Model):
    title = models.CharField(max_length=300)
    subtitle = models.CharField(max_length=500, blank=True)
    description = models.TextField(blank=True)
    cta_primary_text = models.CharField(max_length=100, default='Apply Now')
    cta_primary_url = models.CharField(max_length=200, default='/fellowship/apply/')
    cta_secondary_text = models.CharField(max_length=100, blank=True)
    cta_secondary_url = models.CharField(max_length=200, blank=True)
    background_image = models.ImageField(upload_to='hero/', null=True, blank=True)
    background_video = models.FileField(upload_to='hero/videos/', null=True, blank=True)
    overlay_opacity = models.FloatField(default=0.7)
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Hero Section'
        verbose_name_plural = 'Hero Sections'
        ordering = ['order']

    def __str__(self):
        return self.title


class AboutSection(models.Model):
    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=300, blank=True)
    content = RichTextUploadingField()
    image = models.ImageField(upload_to='about/', null=True, blank=True)
    video_url = models.URLField(blank=True)
    is_active = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'About Section'
        verbose_name_plural = 'About Sections'

    def __str__(self):
        return self.title


class VisionMission(models.Model):
    vision_title = models.CharField(max_length=200, default='Our Vision')
    vision_content = RichTextField()
    mission_title = models.CharField(max_length=200, default='Our Mission')
    mission_content = RichTextField()
    values_title = models.CharField(max_length=200, default='Our Values')
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Vision & Mission'
        verbose_name_plural = 'Vision & Mission'

    def __str__(self):
        return "Vision & Mission"


class CoreValue(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    icon_svg = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Core Value'
        verbose_name_plural = 'Core Values'
        ordering = ['order']

    def __str__(self):
        return self.title


class TeamMember(models.Model):
    CATEGORY_CHOICES = [
        ('leadership', 'Leadership'),
        ('advisory', 'Advisory Board'),
        ('staff', 'Staff'),
        ('fellow', 'Fellow Alumni'),
    ]
    name = models.CharField(max_length=200)
    title = models.CharField(max_length=200)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='staff')
    bio = RichTextField(blank=True)
    photo = models.ImageField(upload_to='team/', null=True, blank=True)
    email = models.EmailField(blank=True)
    linkedin_url = models.URLField(blank=True)
    twitter_url = models.URLField(blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Team Member'
        verbose_name_plural = 'Team Members'
        ordering = ['order', 'name']

    def __str__(self):
        return f"{self.name} - {self.title}"


class NewsArticle(models.Model):
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('published', 'Published'),
        ('archived', 'Archived'),
    ]
    CATEGORY_CHOICES = [
        ('news', 'News'),
        ('blog', 'Blog'),
        ('press', 'Press Release'),
        ('announcement', 'Announcement'),
    ]
    title = models.CharField(max_length=300)
    slug = models.SlugField(max_length=300, unique=True, blank=True)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='news')
    excerpt = models.TextField(max_length=500, blank=True)
    content = RichTextUploadingField()
    featured_image = models.ImageField(upload_to='news/', null=True, blank=True)
    author = models.ForeignKey('accounts.User', on_delete=models.SET_NULL, null=True, related_name='articles')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    is_featured = models.BooleanField(default=False)
    views_count = models.PositiveIntegerField(default=0)
    tags = models.CharField(max_length=500, blank=True, help_text='Comma-separated tags')
    meta_title = models.CharField(max_length=200, blank=True)
    meta_description = models.TextField(blank=True)
    published_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'News Article'
        verbose_name_plural = 'News Articles'
        ordering = ['-published_at', '-created_at']

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def get_tags_list(self):
        return [t.strip() for t in self.tags.split(',') if t.strip()]


class Event(models.Model):
    STATUS_CHOICES = [
        ('upcoming', 'Upcoming'),
        ('ongoing', 'Ongoing'),
        ('past', 'Past'),
        ('cancelled', 'Cancelled'),
    ]
    TYPE_CHOICES = [
        ('conference', 'Conference'),
        ('workshop', 'Workshop'),
        ('seminar', 'Seminar'),
        ('hackathon', 'Hackathon'),
        ('networking', 'Networking'),
        ('webinar', 'Webinar'),
        ('other', 'Other'),
    ]
    title = models.CharField(max_length=300)
    slug = models.SlugField(max_length=300, unique=True, blank=True)
    type = models.CharField(max_length=20, choices=TYPE_CHOICES, default='conference')
    description = RichTextUploadingField()
    short_description = models.TextField(max_length=500, blank=True)
    featured_image = models.ImageField(upload_to='events/', null=True, blank=True)
    start_date = models.DateTimeField()
    end_date = models.DateTimeField()
    location = models.CharField(max_length=300, blank=True)
    venue = models.CharField(max_length=300, blank=True)
    is_virtual = models.BooleanField(default=False)
    virtual_link = models.URLField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='upcoming')
    registration_url = models.URLField(blank=True)
    capacity = models.PositiveIntegerField(null=True, blank=True)
    is_featured = models.BooleanField(default=False)
    is_free = models.BooleanField(default=True)
    ticket_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Event'
        verbose_name_plural = 'Events'
        ordering = ['start_date']

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)


class Testimonial(models.Model):
    name = models.CharField(max_length=200)
    title = models.CharField(max_length=200, blank=True)
    organization = models.CharField(max_length=200, blank=True)
    country = models.CharField(max_length=100, blank=True)
    photo = models.ImageField(upload_to='testimonials/', null=True, blank=True)
    quote = models.TextField()
    rating = models.PositiveIntegerField(default=5, choices=[(i, i) for i in range(1, 6)])
    category = models.CharField(max_length=50, blank=True)
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Testimonial'
        verbose_name_plural = 'Testimonials'
        ordering = ['order', '-created_at']

    def __str__(self):
        return f"{self.name} - {self.organization}"


class GalleryImage(models.Model):
    CATEGORY_CHOICES = [
        ('events', 'Events'),
        ('fellowship', 'Fellowship'),
        ('labs', 'Laboratories'),
        ('community', 'Community'),
        ('general', 'General'),
    ]
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='gallery/')
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='general')
    caption = models.TextField(blank=True)
    event = models.ForeignKey(Event, null=True, blank=True, on_delete=models.SET_NULL, related_name='gallery_images')
    is_featured = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Gallery Image'
        verbose_name_plural = 'Gallery Images'
        ordering = ['order', '-created_at']

    def __str__(self):
        return self.title


class DonationTier(models.Model):
    name = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    currency = models.CharField(max_length=10, default='USD')
    description = models.TextField()
    benefits = models.TextField(blank=True, help_text='One benefit per line')
    color = models.CharField(max_length=10, default='#0B6E4F')
    is_featured = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Donation Tier'
        verbose_name_plural = 'Donation Tiers'
        ordering = ['order', 'amount']

    def __str__(self):
        return f"{self.name} - {self.currency} {self.amount}"

    def get_benefits_list(self):
        return [b.strip() for b in self.benefits.split('\n') if b.strip()]
