from django.conf import settings
from django.db import models
from apps.prompts.models import Prompt


class ImageRequest(models.Model):
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("processing", "Processing"),
        ("completed", "Completed"),
        ("rejected", "Rejected"),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="image_requests"
    )

    prompt = models.ForeignKey(
        Prompt,
        on_delete=models.CASCADE,
        related_name="image_requests"
    )

    reference_image = models.ImageField(upload_to="references/")
    generated_image = models.ImageField(
        upload_to="generated/",
        blank=True,
        null=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="pending"
    )

    retry_count = models.PositiveSmallIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Request #{self.id}"