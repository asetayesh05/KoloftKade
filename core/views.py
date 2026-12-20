import random

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login as auth_login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponseBadRequest
from django.views.decorators.http import require_POST
from django.db.models import Count
from django.contrib.auth.models import User
from .forms import RegisterForm, ProfilePhotoForm
from .models import Profile, Vote


def home(request):
    """
    صفحه اصلی — فید عکس‌ها (مثل اینستاگرام).
    ۳ نفر کلفت‌تر (بیشترین رای) اول، سپس بقیه به صورت رندوم.
    قابل مشاهده برای همه؛ رأی‌دهی نیاز به ورود دارد.
    """
    users_with_photo = (
        User.objects.select_related('profile')
        .filter(profile__photo__isnull=False)
        .exclude(profile__photo='')
        .annotate(vote_count=Count('votes_received'))
    )

    top3 = list(users_with_photo.order_by('-vote_count', 'date_joined')[:3])
    top3_ids = {u.id for u in top3}

    rest = list(users_with_photo.exclude(id__in=top3_ids))
    random.shuffle(rest)

    feed_users = top3 + rest

    voted_target_ids = set()
    if request.user.is_authenticated:
        voted_target_ids = set(
            Vote.objects.filter(voter=request.user).values_list('target_id', flat=True)
        )

    context = {
        'feed_users': feed_users,
        'voted_target_ids': voted_target_ids,
    }
    return render(request, 'core/home.html', context)


@login_required
def dashboard(request):
    """داشبورد شخصی کاربر لاگین‌شده."""
    try:
        profile = request.user.profile
    except Profile.DoesNotExist:
        profile = Profile.objects.create(user=request.user)

    my_vote_count = Vote.objects.filter(target=request.user).count()
    voted_target_ids = set(
        Vote.objects.filter(voter=request.user).values_list('target_id', flat=True)
    )

    context = {
        'profile': profile,
        'my_photo': profile.photo,
        'my_vote_count': my_vote_count,
        'voted_target_ids': voted_target_ids,
    }
    return render(request, 'core/dashboard.html', context)


def register(request):
    """ثبت‌نام کاربر جدید."""
    if request.user.is_authenticated:
        return redirect('core:dashboard')

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            Profile.objects.create(user=user)
            auth_login(request, user)
            messages.success(request, 'حساب کاربری با موفقیت ساخته شد و وارد شدید. ✨')
            return redirect('core:upload_photo')
    else:
        form = RegisterForm()

    return render(request, 'core/register.html', {'form': form})


@login_required
def upload_photo(request):
    """آپلود عکس پروفایل."""
    profile, _ = Profile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        form = ProfilePhotoForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'عکس پروفایل با آپلود شد. ✨')
            return redirect('core:dashboard')
    else:
        form = ProfilePhotoForm(instance=profile)

    return render(request, 'core/upload.html', {'form': form, 'profile': profile})


@require_POST
@login_required
def vote(request):
    """ثبت رای به یک کاربر (فقط POST)."""
    target_id = request.POST.get('target_user_id')
    if not target_id:
        return HttpResponseBadRequest('رای نامعتبر است.')

    target = get_object_or_404(User, id=target_id)

    if target == request.user:
        messages.error(request, 'نمی‌توانید به خودتان رای دهید.')
        return redirect('core:home')

    if Vote.objects.filter(voter=request.user, target=target).exists():
        messages.info(request, 'قبلاً به این شخص رای داده‌اید.')
        return redirect('core:home')

    Vote.objects.create(voter=request.user, target=target)
    messages.success(request, 'رای شما با موفقیت ثبت شد! 🎉')
    return redirect('core:home')
