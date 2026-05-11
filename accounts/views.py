from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth import get_user_model
from .forms import UserProfileForm
from fellowship.models import FellowProfile

User = get_user_model()


@login_required
def profile(request):
    try:
        fellow = request.user.fellow_profile
    except FellowProfile.DoesNotExist:
        fellow = None
    context = {
        'profile_user': request.user,
        'fellow': fellow,
        'page_title': 'My Profile',
    }
    return render(request, 'accounts/profile.html', context)


@login_required
def edit_profile(request):
    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your profile has been updated successfully.')
            return redirect('accounts:profile')
    else:
        form = UserProfileForm(instance=request.user)
    context = {
        'form': form,
        'page_title': 'Edit Profile',
    }
    return render(request, 'accounts/edit_profile.html', context)


def fellow_directory(request):
    fellows = FellowProfile.objects.filter(
        show_in_directory=True
    ).select_related('user', 'cohort').order_by('-created_at')
    context = {
        'fellows': fellows,
        'page_title': 'Fellow Directory',
    }
    return render(request, 'accounts/directory.html', context)
