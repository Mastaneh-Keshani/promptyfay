from django.db import models
from apps.prompts.models import Prompt


class PromptImage(models.Model):
    prompt = models.ForeignKey(
        Prompt,
        on_delete=models.CASCADE,
        related_name="images"
    )

    image = models.ImageField(upload_to="prompts/")

    alt = models.CharField(max_length=255, blank=True)

    is_main = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.alt or f"Image {self.id}"