from rest_framework.permissions import BasePermission

class ProjectModelPermissions(BasePermission):

    def has_permission(self, request, view):

        if request.method == "GET":
            return request.user.has_perm("projects.view_project")

        elif request.method == "POST":
            return request.user.has_perm("projects.add_project")

        elif request.method in ["PUT", "PATCH"]:
            return request.user.has_perm("projects.change_project")

        elif request.method == "DELETE":
            return request.user.has_perm("projects.delete_project")

        return False
