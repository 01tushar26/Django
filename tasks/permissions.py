from rest_framework.permissions import BasePermission

class TaskModelPermissions(BasePermission) :

    def has_permission(self, request, view):

        
        if request.method == "GET":
            return request.user.has_perm("tasks.view_task")

        
        elif request.method == "POST":
            return request.user.has_perm("tasks.add_task")

        
        elif request.method in ["PUT", "PATCH"]:
            return request.user.has_perm("tasks.change_task")

        
        elif request.method == "DELETE":
            return request.user.has_perm("tasks.delete_task")

        return False