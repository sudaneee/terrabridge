from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import Message, DiscussionThread, DiscussionReply


@login_required
def inbox(request):
    received = Message.objects.filter(
        recipient=request.user, is_archived=False
    ).select_related('sender').order_by('-created_at')
    context = {'messages_list': received, 'page_title': 'Inbox'}
    return render(request, 'communications/inbox.html', context)


@login_required
def compose(request):
    from django.contrib.auth import get_user_model
    User = get_user_model()
    if request.method == 'POST':
        recipient_id = request.POST.get('recipient')
        subject = request.POST.get('subject', '')
        body = request.POST.get('body', '')
        recipient = get_object_or_404(User, pk=recipient_id)
        Message.objects.create(
            sender=request.user,
            recipient=recipient,
            subject=subject,
            body=body
        )
        messages.success(request, 'Message sent successfully.')
        return redirect('communications:inbox')
    users = User.objects.exclude(pk=request.user.pk).order_by('first_name')
    context = {'users': users, 'page_title': 'Compose Message'}
    return render(request, 'communications/compose.html', context)


@login_required
def message_detail(request, pk):
    msg = get_object_or_404(Message, pk=pk)
    if msg.recipient == request.user and not msg.is_read:
        msg.is_read = True
        msg.read_at = timezone.now()
        msg.save()
    context = {'msg': msg, 'page_title': msg.subject}
    return render(request, 'communications/message_detail.html', context)


@login_required
def forum_home(request):
    category = request.GET.get('category', '')
    threads = DiscussionThread.objects.select_related('author').prefetch_related('replies').order_by('-is_pinned', '-created_at')
    if category:
        threads = threads.filter(category=category)
    from django.core.paginator import Paginator
    paginator = Paginator(threads, 15)
    page = request.GET.get('page', 1)
    threads_page = paginator.get_page(page)
    context = {
        'threads': threads_page,
        'current_category': category,
        'categories': DiscussionThread.CATEGORY_CHOICES,
        'page_title': 'Community Forum',
    }
    return render(request, 'communications/forum.html', context)


@login_required
def thread_detail(request, pk):
    thread = get_object_or_404(DiscussionThread, pk=pk)
    thread.views_count += 1
    thread.save(update_fields=['views_count'])
    replies = thread.replies.select_related('author').order_by('created_at')
    if request.method == 'POST':
        content = request.POST.get('content', '').strip()
        if content:
            DiscussionReply.objects.create(
                thread=thread,
                author=request.user,
                content=content
            )
            messages.success(request, 'Reply posted.')
            return redirect('communications:thread_detail', pk=pk)
    context = {
        'thread': thread,
        'replies': replies,
        'page_title': thread.title,
    }
    return render(request, 'communications/thread_detail.html', context)


@login_required
def new_thread(request):
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        category = request.POST.get('category', 'general')
        content = request.POST.get('content', '').strip()
        if title and content:
            thread = DiscussionThread.objects.create(
                title=title,
                category=category,
                author=request.user,
                content=content
            )
            messages.success(request, 'Thread created successfully.')
            return redirect('communications:thread_detail', pk=thread.pk)
    context = {
        'categories': DiscussionThread.CATEGORY_CHOICES,
        'page_title': 'New Discussion Thread',
    }
    return render(request, 'communications/new_thread.html', context)
