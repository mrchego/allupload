class SystemUserError(Exception):
    """Base exception for system user violations."""


class SystemUserDeleteError(SystemUserError):
    """Raised when attempting to delete a system user."""


class SystemUserModifyError(SystemUserError):
    """Raised when attempting to modify a system user."""
