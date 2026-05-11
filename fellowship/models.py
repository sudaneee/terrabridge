from django.db import models
from django.conf import settings
from ckeditor.fields import RichTextField


class FellowshipProgram(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    description = RichTextField()
    short_description = models.TextField(max_length=500, blank=True)
    banner_image = models.ImageField(upload_to='fellowship/', null=True, blank=True)
    duration_months = models.PositiveIntegerField(default=12)
    stipend_amount = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    stipend_currency = models.CharField(max_length=10, default='USD')
    eligibility = RichTextField(blank=True)
    benefits = RichTextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Fellowship Program'
        verbose_name_plural = 'Fellowship Programs'

    def __str__(self):
        return self.name


class Cohort(models.Model):
    STATUS_CHOICES = [
        ('upcoming', 'Upcoming'),
        ('accepting', 'Accepting Applications'),
        ('reviewing', 'Under Review'),
        ('active', 'Active'),
        ('completed', 'Completed'),
    ]
    program = models.ForeignKey(FellowshipProgram, on_delete=models.CASCADE, related_name='cohorts')
    name = models.CharField(max_length=200)
    cohort_number = models.PositiveIntegerField()
    year = models.PositiveIntegerField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='upcoming')
    application_open = models.DateTimeField()
    application_close = models.DateTimeField()
    program_start = models.DateField(null=True, blank=True)
    program_end = models.DateField(null=True, blank=True)
    max_fellows = models.PositiveIntegerField(default=30)
    description = RichTextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Cohort'
        verbose_name_plural = 'Cohorts'
        ordering = ['-year', '-cohort_number']

    def __str__(self):
        return f"{self.program.name} - Cohort {self.cohort_number} ({self.year})"

    @property
    def applications_count(self):
        return self.applications.count()

    @property
    def is_open(self):
        from django.utils import timezone
        now = timezone.now()
        return self.status == 'accepting' and self.application_open <= now <= self.application_close


class Application(models.Model):
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('under_review', 'Under Review'),
        ('shortlisted', 'Shortlisted'),
        ('interview_scheduled', 'Interview Scheduled'),
        ('interview_done', 'Interview Done'),
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
        ('withdrawn', 'Withdrawn'),
    ]
    applicant = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='applications')
    cohort = models.ForeignKey(Cohort, on_delete=models.CASCADE, related_name='applications')
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default='draft')
    tracking_id = models.CharField(max_length=20, unique=True, blank=True)

    # Personal Information
    date_of_birth = models.DateField(null=True, blank=True)
    gender = models.CharField(max_length=20, blank=True)
    nationality = models.CharField(max_length=100, blank=True)
    country_of_residence = models.CharField(max_length=100, blank=True)
    city = models.CharField(max_length=100, blank=True)
    phone = models.CharField(max_length=20, blank=True)

    # Academic Background
    highest_degree = models.CharField(max_length=100, blank=True)
    field_of_study = models.CharField(max_length=200, blank=True)
    institution = models.CharField(max_length=300, blank=True)
    graduation_year = models.PositiveIntegerField(null=True, blank=True)
    gpa = models.DecimalField(max_digits=4, decimal_places=2, null=True, blank=True)

    # Application Content
    statement_of_purpose = models.TextField(blank=True)
    research_interest = models.TextField(blank=True)
    innovation_proposal = models.TextField(blank=True)
    skills = models.TextField(blank=True)
    experience = models.TextField(blank=True)
    achievements = models.TextField(blank=True)
    why_terrabridge = models.TextField(blank=True)

    # Uploads
    cv = models.FileField(upload_to='applications/cv/', null=True, blank=True)
    portfolio = models.FileField(upload_to='applications/portfolio/', null=True, blank=True)
    transcript = models.FileField(upload_to='applications/transcripts/', null=True, blank=True)
    photo = models.ImageField(upload_to='applications/photos/', null=True, blank=True)

    # Scores
    academic_score = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    innovation_score = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    leadership_score = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    overall_score = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)

    reviewer_notes = models.TextField(blank=True)
    rejection_reason = models.TextField(blank=True)

    submitted_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Application'
        verbose_name_plural = 'Applications'
        ordering = ['-created_at']
        unique_together = [['applicant', 'cohort']]

    def __str__(self):
        return f"{self.applicant.get_full_name()} - {self.cohort}"

    def save(self, *args, **kwargs):
        if not self.tracking_id:
            import uuid
            self.tracking_id = f"TB{str(uuid.uuid4().int)[:8].upper()}"
        super().save(*args, **kwargs)


class RecommendationLetter(models.Model):
    application = models.ForeignKey(Application, on_delete=models.CASCADE, related_name='recommendations')
    recommender_name = models.CharField(max_length=200)
    recommender_title = models.CharField(max_length=200, blank=True)
    recommender_organization = models.CharField(max_length=300, blank=True)
    recommender_email = models.EmailField()
    letter_file = models.FileField(upload_to='applications/recommendations/', null=True, blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Recommendation Letter'
        verbose_name_plural = 'Recommendation Letters'

    def __str__(self):
        return f"{self.recommender_name} for {self.application}"


class Interview(models.Model):
    STATUS_CHOICES = [
        ('scheduled', 'Scheduled'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
        ('rescheduled', 'Rescheduled'),
    ]
    application = models.ForeignKey(Application, on_delete=models.CASCADE, related_name='interviews')
    interviewer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name='interviews_conducted')
    scheduled_at = models.DateTimeField()
    duration_minutes = models.PositiveIntegerField(default=30)
    meeting_link = models.URLField(blank=True)
    location = models.CharField(max_length=300, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='scheduled')
    notes = models.TextField(blank=True)
    score = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    feedback = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Interview'
        verbose_name_plural = 'Interviews'
        ordering = ['scheduled_at']

    def __str__(self):
        return f"Interview: {self.application} - {self.scheduled_at}"


class FellowProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='fellow_profile')
    cohort = models.ForeignKey(Cohort, on_delete=models.SET_NULL, null=True, related_name='fellows')
    application = models.OneToOneField(Application, on_delete=models.SET_NULL, null=True, blank=True)
    bio = models.TextField(blank=True)
    research_focus = models.CharField(max_length=300, blank=True)
    skills = models.TextField(blank=True)
    achievements = models.TextField(blank=True)
    projects = models.TextField(blank=True)
    is_alumnus = models.BooleanField(default=False)
    graduation_date = models.DateField(null=True, blank=True)
    current_employer = models.CharField(max_length=300, blank=True)
    current_title = models.CharField(max_length=200, blank=True)
    show_in_directory = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Fellow Profile'
        verbose_name_plural = 'Fellow Profiles'

    def __str__(self):
        return f"{self.user.get_full_name()} - Fellow"
