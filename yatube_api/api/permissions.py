from rest_framework import permissions


class IsAuthenticatedAuthorOrReadOnly(permissions.BasePermission):
    """Разрешает чтение всем пользователям.

    Cоздание — аутентифицированным,
    изменение и удаление объекта — только автору.
    """

    def has_permission(self, request, view):
        """Проверяет общие права доступа на уровне запроса."""
        return (
            request.method in permissions.SAFE_METHODS
            or request.user
            and request.user.is_authenticated
        )

    def has_object_permission(self, request, view, instance):
        """Проверяет права доступа к конкретному объекту."""
        return (
            request.method in permissions.SAFE_METHODS
            or instance.author == request.user
        )
