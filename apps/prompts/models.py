from django.db import models
from apps.categories.models import Category
from django.utils.text import slugify

class Prompt(models.Model):
    title = models.CharField(max_length=255)

    slug = models.SlugField(
        unique=True,
        blank=True
    )

    short_description = models.CharField(
        max_length=300
    )

    description = models.TextField()

    price = models.PositiveIntegerField()

    discount_price = models.PositiveIntegerField(
        null=True,
        blank=True
    )

    free_try_count = models.PositiveSmallIntegerField(
        default=3
    )

    estimated_delivery = models.PositiveIntegerField(
        default=5,
        help_text="Minutes"
    )

    is_active = models.BooleanField(default=True)

    category = models.ForeignKey(
        "categories.Category",
        on_delete=models.CASCADE,
        related_name="prompts"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    @property
    def final_price(self):
        return self.discount_price or self.price

    def __str__(self):
        return self.title