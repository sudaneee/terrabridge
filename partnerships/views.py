from django.shortcuts import render
from .models import Partner, PartnerCategory, SponsorshipPackage


def partners_home(request):
    categories = PartnerCategory.objects.filter(is_active=True).prefetch_related(
        'partners'
    )
    featured = Partner.objects.filter(is_active=True, is_featured=True).order_by('order')
    context = {
        'categories': categories,
        'featured': featured,
        'page_title': 'Our Partners',
    }
    return render(request, 'partnerships/home.html', context)


def sponsorship(request):
    packages = SponsorshipPackage.objects.filter(is_active=True).order_by('order', 'amount_usd')
    context = {
        'packages': packages,
        'page_title': 'Sponsorship Opportunities',
    }
    return render(request, 'partnerships/sponsorship.html', context)
