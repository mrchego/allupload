"""
Role model for the accounts app.

Defines role-based permissions and access control.
"""

from django.core.exceptions import ValidationError
from django.db import models
from django.db.models.functions import Lower


class Role(models.Model):
    """
    Role model for the accounts app.

    Defines role-based permissions and access control.
    """

    name = models.CharField(
        max_length=100,
    )

    tenant = models.ForeignKey(
        "tenants.Tenant",
        on_delete=models.CASCADE,
        related_name="roles",
    )

    created_by = models.ForeignKey(
        "accounts.User",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="created_roles",
    )

    is_system = models.BooleanField(
        default=False,
        help_text="System roles cannot be modified by tenants.",
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                Lower("name"),
                "tenant",
                name="unique_role_name_per_tenant_ci",
            ),
        ]

        indexes = [
            models.Index(fields=["tenant"]),
        ]

    def __str__(self):
        return f"{self.name} ({self.tenant})"

    def clean(self):
        self.name = self.name.strip()

        if not self.name:
            raise ValidationError(
                {
                    "name": "Role name cannot be empty.",
                },
            )
