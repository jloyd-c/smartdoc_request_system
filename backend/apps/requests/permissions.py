from rest_framework import permissions


class IsOwnerOrStaff(permissions.BasePermission):
    """
    Object-level permission to only allow owners or staff to access a request.
    """
    
    def has_object_permission(self, request, view, obj):
        # Staff and admin can access any request
        if request.user.is_staff_member() or request.user.is_administrator():
            return True
        
        # Students can only access their own requests
        return obj.user == request.user


class IsStaffOrReadOnly(permissions.BasePermission):
    """
    Only staff can modify requests. Students can only view their own.
    """
    
    def has_permission(self, request, view):
        # Allow authenticated users to read
        if request.method in permissions.SAFE_METHODS:
            return request.user.is_authenticated
        
        # Only staff can modify
        return request.user.is_staff_member() or request.user.is_administrator()


class CanUpdateRequestStatus(permissions.BasePermission):
    """
    Only staff can update request status.
    """
    
    def has_permission(self, request, view):
        return request.user.is_staff_member() or request.user.is_administrator()