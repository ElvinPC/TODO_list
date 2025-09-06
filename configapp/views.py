from django.shortcuts import get_object_or_404
from rest_framework.response import Response
from drf_yasg.openapi import Response
from drf_yasg.utils import swagger_auto_schema
from rest_framework.generics import get_object_or_404
from rest_framework.views import APIView
from configapp.make_token import *
from configapp.models import *
from configapp.serializers import UserSerializers, LoginSerializers

class LoginUser(APIView):
    @swagger_auto_schema(request_body=LoginSerializers)
    def post(self,request):
        serializer = LoginSerializers(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = get_object_or_404(User,username = serializer.validated_data.get('username'))
        token = get_token_for_user(user)
        return Response(data=token)
class ToDoListApi(APIView):
    @swagger_auto_schema(request_body=UserSerializers)
    def post(self,request):
        serializer = UserSerializers(data=request.data)
