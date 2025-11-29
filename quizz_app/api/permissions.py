from rest_framework import permissions

class IsOwner(permissions.BasePermission):
    """
    Permission that grants access only if the requesting user owns the object.
    """
    def has_object_permission(self, request, view, obj):
        """
        Returns True if the object's user matches the requesting user.
        """
        return obj.user == request.user