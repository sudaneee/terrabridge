from django.db import models
from django.conf import settings
from ckeditor.fields import RichTextField


class Laboratory(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    description = RichTextField()
    image = models.ImageField(upload_to='labs/', null=True, blank=True)
    location = models.CharField(max_length=300, blank=True)
    capacity = models.PositiveIntegerField(default=10)
    manager = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='managed_labs')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Laboratory'
        verbose_name_plural = 'Laboratories'

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            from django.utils.text import slugify
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class Equipment(models.Model):
    STATUS_CHOICES = [
        ('available', 'Available'),
        ('in_use', 'In Use'),
        ('maintenance', 'Under Maintenance'),
        ('retired', 'Retired'),
    ]
    CONDITION_CHOICES = [
        ('excellent', 'Excellent'),
        ('good', 'Good'),
        ('fair', 'Fair'),
        ('poor', 'Poor'),
    ]
    name = models.CharField(max_length=200)
    lab = models.ForeignKey(Laboratory, on_delete=models.CASCADE, related_name='equipment')
    equipment_id = models.CharField(max_length=50, unique=True, blank=True)
    description = models.TextField(blank=True)
    manufacturer = models.CharField(max_length=200, blank=True)
    model_number = models.CharField(max_length=100, blank=True)
    serial_number = models.CharField(max_length=100, blank=True)
    purchase_date = models.DateField(null=True, blank=True)
    purchase_cost = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='available')
    condition = models.CharField(max_length=20, choices=CONDITION_CHOICES, default='good')
    image = models.ImageField(upload_to='equipment/', null=True, blank=True)
    manual_file = models.FileField(upload_to='equipment/manuals/', null=True, blank=True)
    last_maintenance = models.DateField(null=True, blank=True)
    next_maintenance = models.DateField(null=True, blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Equipment'
        verbose_name_plural = 'Equipment'
        ordering = ['name']

    def __str__(self):
        return f"{self.name} ({self.lab.name})"

    def save(self, *args, **kwargs):
        if not self.equipment_id:
            import uuid
            self.equipment_id = f"EQ-{str(uuid.uuid4().hex[:6]).upper()}"
        super().save(*args, **kwargs)


class LabBooking(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    PURPOSE_CHOICES = [
        ('research', 'Research'),
        ('experiment', 'Experiment'),
        ('training', 'Training'),
        ('testing', 'Testing'),
        ('other', 'Other'),
    ]
    lab = models.ForeignKey(Laboratory, on_delete=models.CASCADE, related_name='bookings')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='lab_bookings')
    equipment = models.ManyToManyField(Equipment, blank=True)
    purpose = models.CharField(max_length=20, choices=PURPOSE_CHOICES, default='research')
    description = models.TextField()
    start_datetime = models.DateTimeField()
    end_datetime = models.DateTimeField()
    attendees_count = models.PositiveIntegerField(default=1)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    approved_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='approved_bookings')
    notes = models.TextField(blank=True)
    rejection_reason = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Lab Booking'
        verbose_name_plural = 'Lab Bookings'
        ordering = ['-start_datetime']

    def __str__(self):
        return f"{self.user.get_full_name()} - {self.lab.name} ({self.start_datetime.date()})"


class ExperimentLog(models.Model):
    booking = models.ForeignKey(LabBooking, on_delete=models.CASCADE, related_name='experiment_logs', null=True, blank=True)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='experiment_logs')
    lab = models.ForeignKey(Laboratory, on_delete=models.CASCADE, related_name='experiment_logs')
    title = models.CharField(max_length=300)
    objective = models.TextField()
    procedure = RichTextField()
    results = RichTextField(blank=True)
    conclusion = models.TextField(blank=True)
    observations = models.TextField(blank=True)
    date_conducted = models.DateField()
    attachments = models.FileField(upload_to='experiments/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Experiment Log'
        verbose_name_plural = 'Experiment Logs'
        ordering = ['-date_conducted']

    def __str__(self):
        return f"{self.title} - {self.date_conducted}"
