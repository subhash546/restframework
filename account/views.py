from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .serializers import RegisterSerializers,LoginSerializers
from rest_framework import status 
from rest_framework.permissions import IsAuthenticated, AllowAny
from drf_yasg.utils import swagger_auto_schema


# Create your views here.

class RegisterView(APIView):
    permission_classes=[AllowAny]
    
    @swagger_auto_schema(request_body=RegisterSerializers)
    def post(self, request):
        serializer = RegisterSerializers(data=request.data)

        if serializer.is_valid():
            user = serializer.save()

            return Response({
                "status": True,
                "message": "User Registered Successfully",
                "data": {
                    "id": user.id,
                    "email": user.email
                }
            }, status=status.HTTP_201_CREATED)

        return Response({
            "status": False,
            "message": "Validation Failed",
            "errors": serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)
        
        
class LoginView(APIView):
    permission_classes=[AllowAny]
    
    @swagger_auto_schema(request_body=RegisterSerializers)
    def post(self,request):
        serializer=LoginSerializers(data=request.data)
        if serializer.is_valid():
            return Response({
                "status":True,
                "message":"Login Successful",
                "data":serializer.validated_data
            },status=status.HTTP_200_OK)
        return Response({
            "status": False,
            "message": "Login Failed",
            "errors": serializer.errors
        }, status=400)
        
        
        
class TestProtectedView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response({
            "status": True,
            "message": "You are authenticated!",
            "user": request.user.email
        })
