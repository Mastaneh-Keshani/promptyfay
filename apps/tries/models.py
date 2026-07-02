from django.conf import settings
from django.db import models


class TryPackage(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="try_packages"
    )

    total_tries = models.PositiveIntegerField()
    remaining_tries = models.PositiveIntegerField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.remaining_tries} tries"