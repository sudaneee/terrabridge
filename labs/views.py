from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Laboratory, Equipment, LabBooking, ExperimentLog


def labs_home(request):
    labs = Laboratory.objects.filter(is_active=True).prefetch_related('equipment')
    context = {'labs': labs, 'page_title': 'Laboratories'}
    return render(request, 'labs/home.html', context)


def lab_detail(request, slug):
    lab = get_object_or_404(Laboratory, slug=slug, is_active=True)
    equipment = lab.equipment.filter(status='available').order_by('name')
    context = {
        'lab': lab,
        'equipment': equipment,
        'page_title': lab.name,
    }
    return render(request, 'labs/detail.html', context)


@login_required
def book_lab(request, slug):
    lab = get_object_or_404(Laboratory, slug=slug, is_active=True)
    if request.method == 'POST':
        from .forms import LabBookingForm
        form = LabBookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            booking.lab = lab
            booking.save()
            form.save_m2m()
            messages.success(request, 'Your booking request has been submitted and is pending approval.')
            return redirect('labs:my_bookings')
    else:
        from .forms import LabBookingForm
        form = LabBookingForm()
    context = {'lab': lab, 'form': form, 'page_title': f'Book {lab.name}'}
    return render(request, 'labs/book.html', context)


@login_required
def my_bookings(request):
    bookings = LabBooking.objects.filter(
        user=request.user
    ).select_related('lab').order_by('-created_at')
    context = {'bookings': bookings, 'page_title': 'My Lab Bookings'}
    return render(request, 'labs/my_bookings.html', context)
