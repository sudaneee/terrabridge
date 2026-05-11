from django.contrib import admin
from django.utils.html import format_html
from .models import FellowshipProgram, Cohort, Application, RecommendationLetter, Interview, FellowProfile


class RecommendationInline(admin.TabularInline):
    model = RecommendationLetter
    extra = 0
    fields = ['recommender_name', 'recommender_email', 'recommender_organization', 'letter_file']


class InterviewInline(admin.TabularInline):
    model = Interview
    extra = 0
    fields = ['scheduled_at', 'interviewer', 'status', 'score']


@admin.register(FellowshipProgram)
class FellowshipProgramAdmin(admin.ModelAdmin):
    list_display = ['name', 'duration_months', 'is_active']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Cohort)
class CohortAdmin(admin.ModelAdmin):
    list_display = ['name', 'program', 'year', 'status', 'application_open', 'application_close', 'applications_count', 'max_fellows']
    list_filter = ['status', 'program', 'year']
    list_editable = ['status']


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ['tracking_id', 'applicant_name', 'cohort', 'status', 'overall_score', 'submitted_at']
    list_filter = ['status', 'cohort', 'cohort__year']
    search_fields = ['applicant__first_name', 'applicant__last_name', 'applicant__email', 'tracking_id']
    list_editable = ['status']
    readonly_fields = ['tracking_id', 'submitted_at', 'created_at', 'updated_at']
    inlines = [RecommendationInline, InterviewInline]
    date_hierarchy = 'submitted_at'

    fieldsets = (
        ('Application Info', {'fields': ('tracking_id', 'applicant', 'cohort', 'status')}),
        ('Personal Info', {'fields': ('date_of_birth', 'gender', 'nationality', 'country_of_residence', 'city', 'phone'), 'classes': ('collapse',)}),
        ('Academic', {'fields': ('highest_degree', 'field_of_study', 'institution', 'graduation_year', 'gpa'), 'classes': ('collapse',)}),
        ('Statement', {'fields': ('statement_of_purpose', 'research_interest', 'innovation_proposal', 'skills', 'experience', 'achievements', 'why_terrabridge'), 'classes': ('collapse',)}),
        ('Documents', {'fields': ('cv', 'portfolio', 'transcript', 'photo'), 'classes': ('collapse',)}),
        ('Review', {'fields': ('academic_score', 'innovation_score', 'leadership_score', 'overall_score', 'reviewer_notes', 'rejection_reason'), 'classes': ('collapse',)}),
        ('Timestamps', {'fields': ('submitted_at', 'created_at', 'updated_at'), 'classes': ('collapse',)}),
    )

    def applicant_name(self, obj):
        return obj.applicant.get_full_name()
    applicant_name.short_description = 'Applicant'


@admin.register(FellowProfile)
class FellowProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'cohort', 'research_focus', 'is_alumnus', 'show_in_directory']
    list_filter = ['cohort', 'is_alumnus']
    search_fields = ['user__first_name', 'user__last_name', 'user__email']
