"""
Tenant User model for the tenants app.

Defines the relationship between users and tenants.
"""

from django.db import models


class MembershipStatus(models.TextChoices):
    """
    Represents a user's status within a specific tenant (organization/company).

    Each tenant owns users, inventory, roles, and business data.
    """

    INVITED = "invited", "Invited"
    ACTIVE = "active", "Active"
    SUSPENDED = "suspended", "Suspended"
    REMOVED = "removed", "Removed"


class TenantUser(models.Model):
    """
    Represents a user's relationship with a specific tenant (organization/company).

    Each tenant owns users, inventory, roles, and business data.
    """

    user = models.ForeignKey(
        "accounts.User",
        on_delete=models.CASCADE,
        related_name="tenant_memberships",
    )

    tenant = models.ForeignKey(
        "tenants.Tenant",
        on_delete=models.CASCADE,
        related_name="memberships",
    )

    status = models.CharField(
        max_length=20,
        choices=MembershipStatus.choices,
        default=MembershipStatus.INVITED,
    )

    joined_at = models.DateTimeField(auto_now_add=True)

    activated_at = models.DateTimeField(
        null=True,
        blank=True,
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["user", "tenant"],
                name="unique_user_tenant",
            )
        ]

        indexes = [
            models.Index(fields=["tenant", "status"]),
            models.Index(fields=["user", "status"]),
        ]

    def __str__(self):
        return f"{self.user} @ {self.tenant}"
