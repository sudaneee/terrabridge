from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.core.paginator import Paginator
from django.http import HttpResponse
from django.utils import timezone
from django.views.decorators.http import require_POST
from django.views.decorators.cache import cache_page

from .models import (
    HeroSection, NewsArticle, Event, Testimonial,
    GalleryImage, TeamMember, DonationTier, AboutSection,
    VisionMission, CoreValue
)
from core.models import (
    SiteSettings, FAQ, ContactMessage, NewsletterSubscriber,
    ImpactStatistic, SEOSettings
)
from partnerships.models import Partner
from research.models import Publication, EngineeringProject
from fellowship.models import FellowshipProgram, Cohort
from .forms import ContactForm, NewsletterForm


def home(request):
    hero = HeroSection.objects.filter(is_active=True).first()
    stats = ImpactStatistic.objects.filter(is_active=True)
    featured_news = NewsArticle.objects.filter(status='published', is_featured=True).select_related('author')[:3]
    recent_news = NewsArticle.objects.filter(status='published').select_related('author')[:6]
    upcoming_events = Event.objects.filter(
        status='upcoming',
        start_date__gte=timezone.now()
    ).order_by('start_date')[:4]
    testimonials = Testimonial.objects.filter(is_active=True, is_featured=True).order_by('order')[:6]
    partners = Partner.objects.filter(is_active=True, show_on_homepage=True).order_by('order')[:12]
    featured_projects = EngineeringProject.objects.filter(is_featured=True).select_related('team_lead')[:3]
    featured_publications = Publication.objects.filter(status='published', is_featured=True)[:3]
    active_cohort = Cohort.objects.filter(status='accepting').select_related('program').first()
    about = AboutSection.objects.filter(is_active=True).first()
    values = CoreValue.objects.filter(is_active=True)[:6]

    context = {
        'hero': hero,
        'stats': stats,
        'featured_news': featured_news,
        'recent_news': recent_news,
        'upcoming_events': upcoming_events,
        'testimonials': testimonials,
        'partners': partners,
        'featured_projects': featured_projects,
        'featured_publications': featured_publications,
        'active_cohort': active_cohort,
        'about': about,
        'values': values,
        'newsletter_form': NewsletterForm(),
        'page_title': 'Home',
    }
    return render(request, 'website/home.html', context)


def about(request):
    about_section = AboutSection.objects.filter(is_active=True).first()
    team_leaders = TeamMember.objects.filter(is_active=True, category='leadership').order_by('order')
    timeline_events = Event.objects.filter(status='past').order_by('-start_date')[:8]
    stats = ImpactStatistic.objects.filter(is_active=True)
    values = CoreValue.objects.filter(is_active=True)

    context = {
        'about': about_section,
        'team_leaders': team_leaders,
        'timeline_events': timeline_events,
        'stats': stats,
        'values': values,
        'page_title': 'About Us',
    }
    return render(request, 'website/about.html', context)


def vision_mission(request):
    vm = VisionMission.objects.filter(is_active=True).first()
    values = CoreValue.objects.filter(is_active=True)
    context = {
        'vm': vm,
        'values': values,
        'page_title': 'Vision & Mission',
    }
    return render(request, 'website/vision_mission.html', context)


def leadership(request):
    leaders = TeamMember.objects.filter(is_active=True, category='leadership').order_by('order')
    advisory = TeamMember.objects.filter(is_active=True, category='advisory').order_by('order')
    staff = TeamMember.objects.filter(is_active=True, category='staff').order_by('order')
    context = {
        'leaders': leaders,
        'advisory': advisory,
        'staff': staff,
        'page_title': 'Leadership Team',
    }
    return render(request, 'website/leadership.html', context)


def fellowship_overview(request):
    programs = FellowshipProgram.objects.filter(is_active=True)
    active_cohort = Cohort.objects.filter(status='accepting').select_related('program').first()
    past_cohorts = Cohort.objects.filter(status='completed').select_related('program').order_by('-year')[:5]
    context = {
        'programs': programs,
        'active_cohort': active_cohort,
        'past_cohorts': past_cohorts,
        'page_title': 'Fellowship Program',
    }
    return render(request, 'website/fellowship.html', context)


def research_overview(request):
    publications = Publication.objects.filter(status='published').select_related('category')[:6]
    projects = EngineeringProject.objects.filter(is_featured=True).select_related('team_lead')[:6]
    context = {
        'publications': publications,
        'projects': projects,
        'page_title': 'Research & Innovation',
    }
    return render(request, 'website/research.html', context)


def laboratories_overview(request):
    from labs.models import Laboratory
    labs = Laboratory.objects.filter(is_active=True)
    context = {
        'labs': labs,
        'page_title': 'Laboratories',
    }
    return render(request, 'website/laboratories.html', context)


def partners_page(request):
    from partnerships.models import PartnerCategory
    categories = PartnerCategory.objects.filter(is_active=True).prefetch_related('partners')
    featured = Partner.objects.filter(is_active=True, is_featured=True).order_by('order')
    context = {
        'categories': categories,
        'featured_partners': featured,
        'page_title': 'Our Partners',
    }
    return render(request, 'website/partners.html', context)


def news_list(request):
    category = request.GET.get('category', '')
    queryset = NewsArticle.objects.filter(status='published').select_related('author').order_by('-published_at')
    if category:
        queryset = queryset.filter(category=category)
    paginator = Paginator(queryset, 9)
    page = request.GET.get('page', 1)
    articles = paginator.get_page(page)
    featured = NewsArticle.objects.filter(status='published', is_featured=True).select_related('author').first()
    context = {
        'articles': articles,
        'featured': featured,
        'current_category': category,
        'page_title': 'News & Articles',
    }
    return render(request, 'website/news_list.html', context)


def news_detail(request, slug):
    article = get_object_or_404(NewsArticle, slug=slug, status='published')
    article.views_count += 1
    article.save(update_fields=['views_count'])
    related = NewsArticle.objects.filter(
        status='published', category=article.category
    ).exclude(pk=article.pk).select_related('author')[:3]
    context = {
        'article': article,
        'related': related,
        'page_title': article.title,
    }
    return render(request, 'website/news_detail.html', context)


def events_list(request):
    now = timezone.now()
    upcoming = Event.objects.filter(start_date__gte=now).order_by('start_date')
    past = Event.objects.filter(start_date__lt=now).order_by('-start_date')[:6]
    context = {
        'upcoming': upcoming,
        'past': past,
        'page_title': 'Events',
    }
    return render(request, 'website/events_list.html', context)


def event_detail(request, slug):
    event = get_object_or_404(Event, slug=slug)
    gallery = event.gallery_images.all()[:8]
    context = {
        'event': event,
        'gallery': gallery,
        'page_title': event.title,
    }
    return render(request, 'website/event_detail.html', context)


def gallery(request):
    category = request.GET.get('category', '')
    images = GalleryImage.objects.all().order_by('order', '-created_at')
    if category:
        images = images.filter(category=category)
    paginator = Paginator(images, 24)
    page = request.GET.get('page', 1)
    images = paginator.get_page(page)
    context = {
        'images': images,
        'current_category': category,
        'categories': GalleryImage.CATEGORY_CHOICES,
        'page_title': 'Gallery',
    }
    return render(request, 'website/gallery.html', context)


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            msg = form.save(commit=False)
            msg.ip_address = request.META.get('REMOTE_ADDR')
            msg.save()
            messages.success(request, 'Your message has been sent successfully. We\'ll get back to you soon!')
            return redirect('website:contact')
    else:
        form = ContactForm()
    site = SiteSettings.get_settings()
    context = {
        'form': form,
        'site': site,
        'page_title': 'Contact Us',
    }
    return render(request, 'website/contact.html', context)


def faq(request):
    faqs = FAQ.objects.filter(is_active=True).order_by('order')
    categories = faqs.values_list('category', flat=True).distinct()
    context = {
        'faqs': faqs,
        'categories': categories,
        'page_title': 'Frequently Asked Questions',
    }
    return render(request, 'website/faq.html', context)


def donate(request):
    tiers = DonationTier.objects.filter(is_active=True).order_by('order', 'amount')
    context = {
        'tiers': tiers,
        'page_title': 'Support Our Mission',
    }
    return render(request, 'website/donate.html', context)


@require_POST
def newsletter_subscribe(request):
    form = NewsletterForm(request.POST)
    if form.is_valid():
        email = form.cleaned_data['email']
        name = form.cleaned_data.get('name', '')
        subscriber, created = NewsletterSubscriber.objects.get_or_create(
            email=email,
            defaults={'name': name, 'is_active': True}
        )
        if created:
            messages.success(request, 'You have successfully subscribed to our newsletter!')
        else:
            messages.info(request, 'You are already subscribed to our newsletter.')
    else:
        messages.error(request, 'Please enter a valid email address.')
    next_url = request.POST.get('next', '/')
    return redirect(next_url)


def robots_txt(request):
    seo = SEOSettings.objects.filter(is_active=True).first()
    robots = seo.robots_txt if seo else "User-agent: *\nAllow: /"
    return HttpResponse(robots, content_type='text/plain')
