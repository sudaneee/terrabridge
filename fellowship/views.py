from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import FellowshipProgram, Cohort, Application, RecommendationLetter, FellowProfile
from .forms import ApplicationStep1Form, ApplicationStep2Form, ApplicationStep3Form, ApplicationStep4Form


def fellowship_home(request):
    programs = FellowshipProgram.objects.filter(is_active=True)
    active_cohort = Cohort.objects.filter(status='accepting').select_related('program').first()
    context = {
        'programs': programs,
        'active_cohort': active_cohort,
        'page_title': 'Fellowship Program',
    }
    return render(request, 'fellowship/home.html', context)


def programs_list(request):
    programs = FellowshipProgram.objects.filter(is_active=True)
    context = {'programs': programs, 'page_title': 'Fellowship Programs'}
    return render(request, 'fellowship/programs.html', context)


def cohorts_list(request):
    cohorts = Cohort.objects.filter(is_active=True).select_related('program').order_by('-year')
    context = {'cohorts': cohorts, 'page_title': 'Fellowship Cohorts'}
    return render(request, 'fellowship/cohorts.html', context)


@login_required
def apply_step1(request):
    active_cohort = Cohort.objects.filter(status='accepting').select_related('program').first()
    if not active_cohort:
        messages.warning(request, 'Applications are currently closed. Please check back later.')
        return redirect('fellowship:home')

    existing = Application.objects.filter(applicant=request.user, cohort=active_cohort).first()
    if existing and existing.status == 'submitted':
        messages.info(request, 'You have already submitted an application for this cohort.')
        return redirect('fellowship:my_application')

    if request.method == 'POST':
        form = ApplicationStep1Form(request.POST)
        if form.is_valid():
            app, created = Application.objects.get_or_create(
                applicant=request.user,
                cohort=active_cohort,
                defaults={'status': 'draft'}
            )
            for field, value in form.cleaned_data.items():
                setattr(app, field, value)
            app.save()
            request.session['application_id'] = app.id
            return redirect('fellowship:apply_step2')
    else:
        app = Application.objects.filter(applicant=request.user, cohort=active_cohort).first()
        form = ApplicationStep1Form(instance=app) if app else ApplicationStep1Form()

    context = {
        'form': form,
        'cohort': active_cohort,
        'step': 1,
        'total_steps': 4,
        'page_title': 'Apply - Personal Information',
    }
    return render(request, 'fellowship/apply_step1.html', context)


@login_required
def apply_step2(request):
    app_id = request.session.get('application_id')
    if not app_id:
        return redirect('fellowship:apply')
    app = get_object_or_404(Application, id=app_id, applicant=request.user)

    if request.method == 'POST':
        form = ApplicationStep2Form(request.POST, instance=app)
        if form.is_valid():
            form.save()
            return redirect('fellowship:apply_step3')
    else:
        form = ApplicationStep2Form(instance=app)

    context = {
        'form': form,
        'app': app,
        'step': 2,
        'total_steps': 4,
        'page_title': 'Apply - Academic Background',
    }
    return render(request, 'fellowship/apply_step2.html', context)


@login_required
def apply_step3(request):
    app_id = request.session.get('application_id')
    if not app_id:
        return redirect('fellowship:apply')
    app = get_object_or_404(Application, id=app_id, applicant=request.user)

    if request.method == 'POST':
        form = ApplicationStep3Form(request.POST, instance=app)
        if form.is_valid():
            form.save()
            return redirect('fellowship:apply_step4')
    else:
        form = ApplicationStep3Form(instance=app)

    context = {
        'form': form,
        'app': app,
        'step': 3,
        'total_steps': 4,
        'page_title': 'Apply - Statement & Experience',
    }
    return render(request, 'fellowship/apply_step3.html', context)


@login_required
def apply_step4(request):
    app_id = request.session.get('application_id')
    if not app_id:
        return redirect('fellowship:apply')
    app = get_object_or_404(Application, id=app_id, applicant=request.user)

    if request.method == 'POST':
        form = ApplicationStep4Form(request.POST, request.FILES, instance=app)
        if form.is_valid():
            form.save()
            return redirect('fellowship:apply_review')
    else:
        form = ApplicationStep4Form(instance=app)

    context = {
        'form': form,
        'app': app,
        'step': 4,
        'total_steps': 4,
        'page_title': 'Apply - Documents',
    }
    return render(request, 'fellowship/apply_step4.html', context)


@login_required
def apply_review(request):
    app_id = request.session.get('application_id')
    if not app_id:
        return redirect('fellowship:apply')
    app = get_object_or_404(Application, id=app_id, applicant=request.user)
    context = {
        'app': app,
        'page_title': 'Review Your Application',
    }
    return render(request, 'fellowship/apply_review.html', context)


@login_required
def apply_submit(request):
    app_id = request.session.get('application_id')
    if not app_id:
        return redirect('fellowship:apply')
    app = get_object_or_404(Application, id=app_id, applicant=request.user)
    if request.method == 'POST':
        app.status = 'submitted'
        app.submitted_at = timezone.now()
        app.save()
        del request.session['application_id']
        messages.success(request, f'Your application has been submitted! Tracking ID: {app.tracking_id}')
        return redirect('fellowship:application_status', tracking_id=app.tracking_id)
    return redirect('fellowship:apply_review')


@login_required
def my_application(request):
    applications = Application.objects.filter(
        applicant=request.user
    ).select_related('cohort', 'cohort__program').order_by('-created_at')
    context = {
        'applications': applications,
        'page_title': 'My Applications',
    }
    return render(request, 'fellowship/my_application.html', context)


@login_required
def application_status(request, tracking_id):
    app = get_object_or_404(Application, tracking_id=tracking_id, applicant=request.user)
    context = {
        'app': app,
        'page_title': f'Application {app.tracking_id}',
    }
    return render(request, 'fellowship/application_status.html', context)
