"""
Permission model for the accounts app.

Defines role-based permissions and access control.
"""

from django.db import models

from apps.accounts.models.permission import Permission
from apps.accounts.models.role import Role


class RolePermission(models.Model):
    """
    Maps roles to permissions.
    """

    role = models.ForeignKey(
        Role,
        on_delete=models.CASCADE,
        related_name="role_permissions",
    )

    permission = models.ForeignKey(
        Permission,
        on_delete=models.CASCADE,
        related_name="permission_roles",
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["role", "permission"],
                name="unique_role_permission",
            ),
        ]

        indexes = [
            models.Index(fields=["role", "permission"]),
        ]

    def __str__(self) -> str:
        return f"{self.role} → {self.permission}"

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)