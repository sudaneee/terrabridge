from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Count, Q
from django.contrib.auth import get_user_model
from django.utils import timezone
from django.http import JsonResponse
from django.views.decorators.http import require_POST

from fellowship.models import Application, Cohort, FellowProfile
from learning.models import Enrollment, Course
from communications.models import Notification
from website.models import NewsArticle, Event

User = get_user_model()


def _require_staff(view_func):
    from functools import wraps

    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            from django.conf import settings
            return redirect(settings.LOGIN_URL)
        if not (request.user.is_staff or request.user.role in ('admin', 'staff', 'reviewer')):
            messages.error(request, 'You do not have permission to access this area.')
            return redirect('dashboard:home')
        return view_func(request, *args, **kwargs)
    return wrapper


@login_required
def dashboard_home(request):
    user = request.user
    context = {'page_title': 'Dashboard'}

    if user.is_staff or user.role in ('admin', 'staff'):
        total_users = User.objects.count()
        total_applications = Application.objects.count()
        submitted_applications = Application.objects.filter(status='submitted').count()
        active_cohorts = Cohort.objects.filter(status='accepting').count()
        recent_applications = Application.objects.filter(
            status='submitted'
        ).select_related('applicant', 'cohort').order_by('-submitted_at')[:5]
        recent_users = User.objects.order_by('-date_joined')[:5]
        context.update({
            'total_users': total_users,
            'total_applications': total_applications,
            'submitted_applications': submitted_applications,
            'active_cohorts': active_cohorts,
            'recent_applications': recent_applications,
            'recent_users': recent_users,
            'is_admin_view': True,
        })
        return render(request, 'dashboard/admin_dashboard.html', context)

    if user.role == 'reviewer':
        assigned_apps = Application.objects.filter(
            status__in=['submitted', 'under_review']
        ).select_related('applicant', 'cohort').order_by('-submitted_at')[:10]
        context.update({
            'assigned_apps': assigned_apps,
            'is_reviewer_view': True,
        })
        return render(request, 'dashboard/reviewer_dashboard.html', context)

    my_applications = Application.objects.filter(
        applicant=user
    ).select_related('cohort').order_by('-created_at')
    my_enrollments = Enrollment.objects.filter(user=user).select_related('course')[:4]
    unread_notifications = Notification.objects.filter(user=user, is_read=False).count()
    context.update({
        'my_applications': my_applications,
        'my_enrollments': my_enrollments,
        'unread_notifications': unread_notifications,
    })
    return render(request, 'dashboard/fellow_dashboard.html', context)


@login_required
@_require_staff
def admin_dashboard(request):
    total_users = User.objects.count()
    total_applications = Application.objects.count()
    pending_review = Application.objects.filter(status='submitted').count()
    total_fellows = FellowProfile.objects.count()
    total_courses = Course.objects.filter(status='published').count()
    total_enrollments = Enrollment.objects.count()

    app_by_status = Application.objects.values('status').annotate(count=Count('id'))
    monthly_apps = Application.objects.filter(
        submitted_at__gte=timezone.now() - timezone.timedelta(days=30)
    ).count()

    context = {
        'total_users': total_users,
        'total_applications': total_applications,
        'pending_review': pending_review,
        'total_fellows': total_fellows,
        'total_courses': total_courses,
        'total_enrollments': total_enrollments,
        'app_by_status': list(app_by_status),
        'monthly_apps': monthly_apps,
        'page_title': 'Admin Dashboard',
    }
    return render(request, 'dashboard/admin_dashboard.html', context)


@login_required
@_require_staff
def applications_dashboard(request):
    status_filter = request.GET.get('status', '')
    cohort_filter = request.GET.get('cohort', '')
    search = request.GET.get('q', '')

    queryset = Application.objects.select_related(
        'applicant', 'cohort', 'cohort__program'
    ).order_by('-submitted_at')

    if status_filter:
        queryset = queryset.filter(status=status_filter)
    if cohort_filter:
        queryset = queryset.filter(cohort_id=cohort_filter)
    if search:
        queryset = queryset.filter(
            Q(applicant__first_name__icontains=search) |
            Q(applicant__last_name__icontains=search) |
            Q(applicant__email__icontains=search) |
            Q(tracking_id__icontains=search)
        )

    from django.core.paginator import Paginator
    paginator = Paginator(queryset, 20)
    page = request.GET.get('page', 1)
    applications = paginator.get_page(page)
    cohorts = Cohort.objects.all().select_related('program')

    context = {
        'applications': applications,
        'cohorts': cohorts,
        'status_filter': status_filter,
        'cohort_filter': cohort_filter,
        'search': search,
        'page_title': 'Applications',
    }
    return render(request, 'dashboard/applications.html', context)


@login_required
@_require_staff
def review_application(request, pk):
    app = get_object_or_404(Application, pk=pk)
    if request.method == 'POST':
        from .forms import ReviewForm
        form = ReviewForm(request.POST, instance=app)
        if form.is_valid():
            form.save()
            messages.success(request, 'Application review saved.')
            return redirect('dashboard:applications')
    else:
        from .forms import ReviewForm
        form = ReviewForm(instance=app)
    context = {
        'app': app,
        'form': form,
        'page_title': f'Review: {app.applicant.get_full_name()}',
    }
    return render(request, 'dashboard/review_application.html', context)


@login_required
@_require_staff
def users_list(request):
    search = request.GET.get('q', '')
    role = request.GET.get('role', '')
    queryset = User.objects.order_by('-date_joined')
    if search:
        queryset = queryset.filter(
            Q(first_name__icontains=search) |
            Q(last_name__icontains=search) |
            Q(email__icontains=search)
        )
    if role:
        queryset = queryset.filter(role=role)
    from django.core.paginator import Paginator
    paginator = Paginator(queryset, 20)
    page = request.GET.get('page', 1)
    users = paginator.get_page(page)
    context = {
        'users': users,
        'search': search,
        'role_filter': role,
        'page_title': 'User Management',
    }
    return render(request, 'dashboard/users.html', context)


@login_required
@_require_staff
def analytics(request):
    from django.db.models import Count
    app_stats = Application.objects.values('status').annotate(count=Count('id'))
    user_stats = User.objects.values('role').annotate(count=Count('id'))
    context = {
        'app_stats': list(app_stats),
        'user_stats': list(user_stats),
        'page_title': 'Analytics',
    }
    return render(request, 'dashboard/analytics.html', context)


@login_required
def notifications(request):
    all_notifications = Notification.objects.filter(
        user=request.user
    ).order_by('-created_at')
    from django.core.paginator import Paginator
    paginator = Paginator(all_notifications, 20)
    page = request.GET.get('page', 1)
    notifications_page = paginator.get_page(page)
    context = {
        'notifications': notifications_page,
        'page_title': 'Notifications',
    }
    return render(request, 'dashboard/notifications.html', context)


@login_required
@require_POST
def mark_notifications_read(request):
    Notification.objects.filter(user=request.user, is_read=False).update(
        is_read=True,
        read_at=timezone.now()
    )
    if request.htmx:
        return HttpResponse('')
    return redirect('dashboard:notifications')


def require_POST(func):
    from django.views.decorators.http import require_POST as django_require_POST
    return django_require_POST(func)
