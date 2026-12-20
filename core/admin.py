from django.contrib import admin
from django.contrib.auth.models import User
from .models import Profile, Vote


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'created_at')
    list_select_related = ('user',)
    search_fields = ('user__username',)


@admin.register(Vote)
class VoteAdmin(admin.ModelAdmin):
    list_display = ('voter', 'target', 'created_at')
    list_select_related = ('voter', 'target')
    search_fields = ('voter__username', 'target__username')
    list_filter = ('created_at',)
