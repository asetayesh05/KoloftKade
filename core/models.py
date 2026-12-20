from django.db import models
from django.contrib.auth.models import User
from django.db.models import Count


class Profile(models.Model):
    """پروفایل کاربر — ذخیره عکس و اطلاعات تکمیلی"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    photo = models.ImageField(upload_to='profile_photos/', blank=True, null=True, verbose_name='عکس پروفایل')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'پروفایل {self.user.username}'

    @property
    def photo_url(self):
        if self.photo:
            return self.photo.url
        return None

    @property
    def vote_count(self):
        return Vote.objects.filter(target=self.user).count()


class Vote(models.Model):
    """رای یک کاربر به کاربر دیگر (کاندید کلفت‌کده)"""
    voter = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='votes_given', verbose_name='رای‌دهنده'
    )
    target = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='votes_received', verbose_name='دریافت‌کننده رای'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'رای'
        verbose_name_plural = 'راها'
        # هر کاربر فقط یک بار به هر نفر می‌تواند رای دهد
        unique_together = ('voter', 'target')

    def __str__(self):
        return f'{self.voter.username} -> {self.target.username}'

    def clean(self):
        from django.core.exceptions import ValidationError
        if self.voter == self.target:
            raise ValidationError('نمی‌توانید به خودتان رای دهید.')

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)
