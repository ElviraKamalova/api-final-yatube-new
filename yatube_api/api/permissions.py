from rest_framework import permissions


class IsAuthorOrReadOnly(permissions.BasePermission):
    """Разрешает изменение и удаление объекта только его автору."""

    def has_object_permission(self, request, view, instance):
        """Проверяет права доступа к конкретному объекту."""
        return (
            request.method in permissions.SAFE_METHODS
            or instance.author == request.user
        )
