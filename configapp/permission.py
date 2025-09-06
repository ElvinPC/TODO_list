from django.contrib.auth.models import *
from rest_framework.permissions import IsAuthenticated, BasePermission
# from django.contrib.
from rest_framework.response import Response
from rest_framework.views import APIView

# class Permission(APIView):
#     permission_classes = [IsAuthenticated]
class ISAdminPermission(BasePermission):
    def has_permission(self,request,view):
        if request.user.is_admin:
            return True
        elif request.user.is_