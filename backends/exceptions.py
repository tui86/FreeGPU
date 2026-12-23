"""Các exception dùng để báo lỗi registry backend."""


class BackendError(Exception):
    """Lỗi cơ sở của hệ thống backend."""

    pass


class BackendNotRegisteredError(BackendError):
    """Lỗi khi backend cần truy xuất chưa được đăng ký."""

    pass


class BackendAlreadyRegisteredError(BackendError):
    """Lỗi khi backend đã tồn tại trong registry."""

    pass