from django.contrib import admin

from .models import Habit


@admin.register(Habit)
class HabitAdmin(admin.ModelAdmin):
    list_display = (
        'user',
        'related_habit',
        'is_pleasant',
        'is_public',
        'reward',
        'time',
        'place'
    )
    list_filter = (
        'is_pleasant',
        'is_public'
    )
    search_fields = (
        'action',
        'reward',
        'place'
    )
