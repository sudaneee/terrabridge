from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from .models import Publication, EngineeringProject, ResearchCategory


def research_home(request):
    featured_pubs = Publication.objects.filter(status='published', is_featured=True).select_related('category')[:3]
    recent_pubs = Publication.objects.filter(status='published').select_related('category')[:6]
    featured_projects = EngineeringProject.objects.filter(is_featured=True).select_related('team_lead')[:3]
    categories = ResearchCategory.objects.filter(is_active=True)
    context = {
        'featured_pubs': featured_pubs,
        'recent_pubs': recent_pubs,
        'featured_projects': featured_projects,
        'categories': categories,
        'page_title': 'Research & Innovation',
    }
    return render(request, 'research/home.html', context)


def publications_list(request):
    category = request.GET.get('category', '')
    pub_type = request.GET.get('type', '')
    search = request.GET.get('q', '')
    queryset = Publication.objects.filter(status='published').select_related('category').prefetch_related('authors')
    if category:
        queryset = queryset.filter(category__slug=category)
    if pub_type:
        queryset = queryset.filter(type=pub_type)
    if search:
        queryset = queryset.filter(title__icontains=search)
    paginator = Paginator(queryset, 12)
    page = request.GET.get('page', 1)
    publications = paginator.get_page(page)
    categories = ResearchCategory.objects.filter(is_active=True)
    context = {
        'publications': publications,
        'categories': categories,
        'current_category': category,
        'current_type': pub_type,
        'search': search,
        'page_title': 'Publications',
    }
    return render(request, 'research/publications.html', context)


def publication_detail(request, slug):
    pub = get_object_or_404(Publication, slug=slug, status='published')
    related = Publication.objects.filter(
        status='published', category=pub.category
    ).exclude(pk=pub.pk)[:3]
    context = {
        'pub': pub,
        'related': related,
        'page_title': pub.title,
    }
    return render(request, 'research/publication_detail.html', context)


def projects_list(request):
    status = request.GET.get('status', '')
    queryset = EngineeringProject.objects.all().select_related('team_lead', 'category')
    if status:
        queryset = queryset.filter(status=status)
    paginator = Paginator(queryset, 9)
    page = request.GET.get('page', 1)
    projects = paginator.get_page(page)
    context = {
        'projects': projects,
        'current_status': status,
        'page_title': 'Engineering Projects',
    }
    return render(request, 'research/projects.html', context)


def project_detail(request, slug):
    project = get_object_or_404(EngineeringProject, slug=slug)
    related = EngineeringProject.objects.filter(
        category=project.category
    ).exclude(pk=project.pk)[:3]
    context = {
        'project': project,
        'related': related,
        'page_title': project.title,
    }
    return render(request, 'research/project_detail.html', context)
