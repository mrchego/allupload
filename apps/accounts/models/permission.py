"""
Permission model for the accounts app.

Defines role-based permissions and access control.
"""

import re
from django.core.exceptions import ValidationError
from django.db import models


class Permission(models.Model):
    """
    Permission model for the accounts app.

    Defines role-based permissions and access control.
    """

    code = models.CharField(
        max_length=100,
        unique=True,
        help_text="Immutable machine-readable permission code.",
    )

    name = models.CharField(
        max_length=255,
    )

    description = models.TextField(
        blank=True,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    class Meta:
        ordering = ["code"]

    def __str__(self):
        return self.code

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def clean(self):
        self.code = self.code.strip().lower()

        pattern = r"^[a-z0-9_.]+$"

        if not re.match(pattern, self.code):
            raise ValidationError(
                {
                    "code": (
                        "Permission code must contain only "
                        "lowercase letters, numbers, underscores, and dots."
                    ),
                },
            )
