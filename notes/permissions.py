from rest_framework.permissions import BasePermission





class IsNoteOwner(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.owner == request.user