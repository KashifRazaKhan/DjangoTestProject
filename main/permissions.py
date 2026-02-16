from rest_framework import permissions

class IsOrgAdmin(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.role == 'OrgAdmin'

class IsPracticeUser(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.role == 'PracticeUser'

class IsSuperUser(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.role == 'SuperUser'
