"""
Tenant model for the tenants app.

Defines the structure and behavior of tenant (organization/company) entities.
"""

from zoneinfo import available_timezones

from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models
from django.utils.text import slugify


class Tenant(models.Model):
    """
    Represents a tenant (organization/company).

    Each tenant owns users, inventory, roles, and business data.
    """

    name = models.CharField(max_length=255)

    slug = models.SlugField(unique=True)

    email = models.EmailField()

    phone_number = models.CharField(max_length=20)

    country_code = models.CharField(max_length=2)

    physical_address = models.TextField()

    postal_address = models.TextField(blank=True)

    postal_code = models.CharField(max_length=20, blank=True)

    currency = models.CharField(max_length=3, default="KES")

    logo_light = models.URLField(blank=True)

    logo_dark = models.URLField(blank=True)

    timezone = models.CharField(
        max_length=50,
        default="Africa/Nairobi",
    )

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="owned_tenants",
    )

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["owner", "name"],
                name="unique_tenant_name_per_owner",
            ),
        ]

        indexes = [
            models.Index(fields=["owner", "is_active"]),
        ]

    def __str__(self) -> str:
        return str(self.name)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)

        super().save(*args, **kwargs)

    def clean(self):
        if self.timezone not in available_timezones():
            raise ValidationError({"timezone": "Invalid timezone."})
