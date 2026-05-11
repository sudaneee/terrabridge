from django.db import models
from django.utils.text import slugify
from django.conf import settings
from ckeditor_uploader.fields import RichTextUploadingField


class ResearchCategory(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField(blank=True)
    icon_svg = models.TextField(blank=True)
    color = models.CharField(max_length=10, default='#0B6E4F')
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Research Category'
        verbose_name_plural = 'Research Categories'
        ordering = ['order', 'name']

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class Publication(models.Model):
    TYPE_CHOICES = [
        ('journal', 'Journal Article'),
        ('conference', 'Conference Paper'),
        ('technical', 'Technical Report'),
        ('case_study', 'Case Study'),
        ('white_paper', 'White Paper'),
        ('thesis', 'Thesis/Dissertation'),
        ('book', 'Book/Chapter'),
    ]
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('published', 'Published'),
        ('archived', 'Archived'),
    ]
    title = models.CharField(max_length=400)
    slug = models.SlugField(max_length=400, unique=True, blank=True)
    type = models.CharField(max_length=20, choices=TYPE_CHOICES, default='journal')
    category = models.ForeignKey(ResearchCategory, on_delete=models.SET_NULL, null=True, blank=True, related_name='publications')
    authors = models.ManyToManyField(settings.AUTH_USER_MODEL, blank=True, related_name='publications')
    external_authors = models.CharField(max_length=500, blank=True, help_text='Comma-separated names')
    abstract = models.TextField()
    content = RichTextUploadingField(blank=True)
    pdf_file = models.FileField(upload_to='publications/', null=True, blank=True)
    featured_image = models.ImageField(upload_to='publications/', null=True, blank=True)
    journal_name = models.CharField(max_length=300, blank=True)
    volume = models.CharField(max_length=50, blank=True)
    issue = models.CharField(max_length=50, blank=True)
    pages = models.CharField(max_length=50, blank=True)
    doi = models.CharField(max_length=200, blank=True)
    isbn = models.CharField(max_length=50, blank=True)
    external_url = models.URLField(blank=True)
    tags = models.CharField(max_length=500, blank=True)
    citation_count = models.PositiveIntegerField(default=0)
    download_count = models.PositiveIntegerField(default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    is_featured = models.BooleanField(default=False)
    is_open_access = models.BooleanField(default=True)
    published_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Publication'
        verbose_name_plural = 'Publications'
        ordering = ['-published_date', '-created_at']

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def get_tags_list(self):
        return [t.strip() for t in self.tags.split(',') if t.strip()]


class EngineeringProject(models.Model):
    STATUS_CHOICES = [
        ('concept', 'Concept'),
        ('active', 'Active'),
        ('completed', 'Completed'),
        ('on_hold', 'On Hold'),
    ]
    STAGE_CHOICES = [
        ('ideation', 'Ideation'),
        ('research', 'Research'),
        ('prototype', 'Prototype'),
        ('pilot', 'Pilot'),
        ('scale', 'Scale'),
        ('deployed', 'Deployed'),
    ]
    title = models.CharField(max_length=300)
    slug = models.SlugField(unique=True, blank=True)
    category = models.ForeignKey(ResearchCategory, on_delete=models.SET_NULL, null=True, blank=True)
    description = RichTextUploadingField()
    short_description = models.TextField(max_length=500, blank=True)
    featured_image = models.ImageField(upload_to='projects/', null=True, blank=True)
    team_lead = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='led_projects')
    team_members = models.ManyToManyField(settings.AUTH_USER_MODEL, blank=True, related_name='projects')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    stage = models.CharField(max_length=20, choices=STAGE_CHOICES, default='research')
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)
    location = models.CharField(max_length=200, blank=True)
    impact_statement = models.TextField(blank=True)
    sdg_goals = models.CharField(max_length=200, blank=True, help_text='Comma-separated SDG numbers')
    github_url = models.URLField(blank=True)
    demo_url = models.URLField(blank=True)
    is_featured = models.BooleanField(default=False)
    is_open_source = models.BooleanField(default=False)
    tags = models.CharField(max_length=500, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Engineering Project'
        verbose_name_plural = 'Engineering Projects'
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)
