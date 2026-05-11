from django.db import models
from ckeditor.fields import RichTextField


class PartnerCategory(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Partner Category'
        verbose_name_plural = 'Partner Categories'
        ordering = ['order']

    def __str__(self):
        return self.name


class Partner(models.Model):
    TIER_CHOICES = [
        ('platinum', 'Platinum'),
        ('gold', 'Gold'),
        ('silver', 'Silver'),
        ('bronze', 'Bronze'),
        ('supporter', 'Supporter'),
    ]
    name = models.CharField(max_length=200)
    category = models.ForeignKey(PartnerCategory, on_delete=models.SET_NULL, null=True, blank=True, related_name='partners')
    tier = models.CharField(max_length=20, choices=TIER_CHOICES, default='supporter')
    logo = models.ImageField(upload_to='partners/logos/', null=True, blank=True)
    logo_white = models.ImageField(upload_to='partners/logos/', null=True, blank=True)
    website_url = models.URLField(blank=True)
    description = models.TextField(blank=True)
    country = models.CharField(max_length=100, blank=True)
    contact_name = models.CharField(max_length=200, blank=True)
    contact_email = models.EmailField(blank=True)
    partnership_start = models.DateField(null=True, blank=True)
    partnership_end = models.DateField(null=True, blank=True)
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    show_on_homepage = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Partner'
        verbose_name_plural = 'Partners'
        ordering = ['order', 'name']

    def __str__(self):
        return self.name


class SponsorshipPackage(models.Model):
    name = models.CharField(max_length=100)
    tier = models.CharField(max_length=20, default='gold')
    amount_usd = models.DecimalField(max_digits=10, decimal_places=2)
    description = RichTextField()
    benefits = models.TextField(blank=True, help_text='One benefit per line')
    color = models.CharField(max_length=10, default='#D4A017')
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        verbose_name = 'Sponsorship Package'
        verbose_name_plural = 'Sponsorship Packages'
        ordering = ['order', 'amount_usd']

    def __str__(self):
        return f"{self.name} - ${self.amount_usd}"

    def get_benefits_list(self):
        return [b.strip() for b in self.benefits.split('\n') if b.strip()]
