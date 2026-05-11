from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from .models import Course, Lesson, Enrollment, LessonProgress, Certificate


def courses_home(request):
    featured = Course.objects.filter(status='published', is_featured=True).select_related('instructor')[:3]
    recent = Course.objects.filter(status='published').select_related('instructor')[:6]
    context = {
        'featured': featured,
        'recent': recent,
        'page_title': 'Learning Hub',
    }
    return render(request, 'learning/home.html', context)


def courses_list(request):
    level = request.GET.get('level', '')
    search = request.GET.get('q', '')
    queryset = Course.objects.filter(status='published').select_related('instructor')
    if level:
        queryset = queryset.filter(level=level)
    if search:
        queryset = queryset.filter(title__icontains=search)
    paginator = Paginator(queryset, 9)
    page = request.GET.get('page', 1)
    courses = paginator.get_page(page)
    context = {
        'courses': courses,
        'current_level': level,
        'search': search,
        'page_title': 'All Courses',
    }
    return render(request, 'learning/courses.html', context)


def course_detail(request, slug):
    course = get_object_or_404(Course, slug=slug, status='published')
    modules = course.modules.filter(is_active=True).prefetch_related('lessons')
    is_enrolled = False
    enrollment = None
    if request.user.is_authenticated:
        enrollment = Enrollment.objects.filter(user=request.user, course=course).first()
        is_enrolled = enrollment is not None
    context = {
        'course': course,
        'modules': modules,
        'is_enrolled': is_enrolled,
        'enrollment': enrollment,
        'page_title': course.title,
    }
    return render(request, 'learning/course_detail.html', context)


@login_required
def enroll_course(request, slug):
    course = get_object_or_404(Course, slug=slug, status='published')
    enrollment, created = Enrollment.objects.get_or_create(user=request.user, course=course)
    if created:
        messages.success(request, f'You have enrolled in {course.title}!')
    else:
        messages.info(request, 'You are already enrolled in this course.')
    return redirect('learning:course_detail', slug=slug)


@login_required
def lesson_view(request, course_slug, lesson_id):
    course = get_object_or_404(Course, slug=course_slug, status='published')
    lesson = get_object_or_404(Lesson, id=lesson_id, module__course=course)
    enrollment = get_object_or_404(Enrollment, user=request.user, course=course)
    progress, _ = LessonProgress.objects.get_or_create(user=request.user, lesson=lesson)
    if request.method == 'POST':
        from django.utils import timezone
        progress.is_completed = True
        progress.completed_at = timezone.now()
        progress.save()
        messages.success(request, 'Lesson marked as complete!')
        return redirect('learning:lesson', course_slug=course_slug, lesson_id=lesson_id)
    modules = course.modules.filter(is_active=True).prefetch_related('lessons')
    context = {
        'course': course,
        'lesson': lesson,
        'modules': modules,
        'progress': progress,
        'page_title': lesson.title,
    }
    return render(request, 'learning/lesson.html', context)


@login_required
def my_courses(request):
    enrollments = Enrollment.objects.filter(
        user=request.user
    ).select_related('course', 'course__instructor').order_by('-enrolled_at')
    context = {
        'enrollments': enrollments,
        'page_title': 'My Courses',
    }
    return render(request, 'learning/my_courses.html', context)


@login_required
def my_certificates(request):
    certificates = Certificate.objects.filter(
        user=request.user
    ).select_related('course').order_by('-issued_at')
    context = {
        'certificates': certificates,
        'page_title': 'My Certificates',
    }
    return render(request, 'learning/certificates.html', context)
