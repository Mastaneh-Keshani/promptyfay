from django.contrib import admin
from .models import Prompt
from apps.prompt_images.models import PromptImage


class PromptImageInline(admin.TabularInline):
    model = PromptImage
    extra = 1


@admin.register(Prompt)
class PromptAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "category",
        "price",
        "discount_price",
        "is_active",
        "created_at",
    )

    list_filter = (
        "category",
        "is_active",
    )

    search_fields = (
        "title",
        "description",
    )

    prepopulated_fields = {
        "slug": ("title",)
    }

    list_editable = (
        "price",
        "discount_price",
        "is_active",
    )
    inlines = [PromptImageInline]
