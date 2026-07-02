from django.contrib import admin
from .models import PromptImage


@admin.register(PromptImage)
class PromptImageAdmin(admin.ModelAdmin):
    list_display = (
        "prompt",
        "is_main",
    )

    list_filter = (
        "is_main",
    )