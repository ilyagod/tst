from django.contrib import admin

from .models import Lesson


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "name",
        "status",
        "user",
        "created_at",
    )
    ordering = ("-created_at",)
