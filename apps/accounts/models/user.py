"""
User model for the accounts app.

Defines authentication and system-level user behavior.
"""

from django.contrib.auth.models import AbstractUser
from django.db import models


class UserStatus(models.TextChoices):
    """
    Represents a user's status within the system.

    Users can belong to different tenants and have various permissions.
    """

    ACTIVE = "active", "Active"
    SUSPENDED = "suspended", "Suspended"
    INACTIVE = "inactive", "Inactive"


class User(AbstractUser):
    """
    Represents a user within the system.

    Users can belong to different tenants and have various permissions.
    """

    username = None

    email = models.EmailField(
        unique=True,
    )

    avatar = models.URLField(blank=True)

    phone_number = models.CharField(
        max_length=20,
        blank=True,
    )

    address = models.TextField(blank=True)

    status = models.CharField(
        max_length=20,
        choices=UserStatus.choices,
        default=UserStatus.ACTIVE,
    )

    is_system = models.BooleanField(default=False)

    email_verified_at = models.DateTimeField(
        null=True,
        blank=True,
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    USERNAME_FIELD = "email"

    REQUIRED_FIELDS = []

    class Meta:
        indexes = [
            models.Index(fields=["status"]),
        ]

    def clean(self):
        self.email = self.email.lower().strip()

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    @property
    def is_email_verified(self):
        return self.email_verified_at is not None

    def __str__(self):
        return self.email
