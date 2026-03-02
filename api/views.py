from django.shortcuts import render
from rest_framework.decorators import api_view
from student.models import Student
from rest_framework import status
from .serializer import StudentSerializer,EmployeeSerializer
from rest_framework.response import Response
from employee.models import Employee
from  django.shortcuts import get_object_or_404

from rest_framework.views import APIView
from rest_framework import mixins ,generics ,viewsets

from blog.models import Blog,Comment
from blog.serializer import BlogSerializer,CommentSerializer


# Create your views here.
@api_view(['GET','POST'])
def getstudents(request):
    if request.method == "GET":
        students = Student.objects.order_by("id")
        serializer= StudentSerializer(students,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)
    elif request.method == "POST":
        serializer=StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        else :
            print(serializer.errors) 
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
        
@api_view(['GET','PUT','DELETE'])
def editstudent(request,pk):
    try:
        student=Student.objects.get(pk=pk)
    except Student.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    if request.method == "GET":
       serializer=StudentSerializer(student)
       return Response(serializer.data,status=status.HTTP_200_OK)
    elif request.method == "PUT":
        serializer=StudentSerializer(student,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_200_OK)
        else:
            print(serializer.errors)
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    elif request.method == "DELETE":
        student.delete()
        return Response(status=status.HTTP_200_OK)
'''     
        
class getEmployee(APIView):
    
    def get(self,request):
        employee= Employee.objects.all()
        serializer=EmployeeSerializer(employee,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)
    
    def post(self,request):
        serializer=EmployeeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    
class singleEmployee(APIView):
     def get(self,request,pk):
         employee=get_object_or_404(Employee,pk=pk)
         serializer=EmployeeSerializer(employee)
         return Response(serializer.data,status=status.HTTP_200_OK)
     
     def put(self,request,pk):
        employee=get_object_or_404(Employee,pk=pk)
        serializer=EmployeeSerializer(employee,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_202_ACCEPTED)
        
     def delete(self,request,pk):
         employee=get_object_or_404(Employee,pk=pk)
         employee.delete()
         return Response(status=status.HTTP_204_NO_CONTENT)
         
        '''
'''     
class getEmployee (mixins.ListModelMixin,mixins.CreateModelMixin,generics.GenericAPIView):
    queryset=Employee.objects.order_by("id")
    serializer_class=EmployeeSerializer
    
    def get(self,request):
        return self.list(request)
    
    def post(self, request ):
        return self.create(request)
    
class singleEmployee(mixins.RetrieveModelMixin,mixins.UpdateModelMixin,mixins.DestroyModelMixin,generics.GenericAPIView):
    queryset=Employee.objects.all()
    serializer_class=EmployeeSerializer
    
    def get(self, request,pk):
        return self.retrieve(request,pk=pk)
    
    def put(self,request,pk):
        return self.update(request,pk=pk)
    
    def delete(self,request,pk):
        return self.destroy(request,pk=pk)
    
    '''
'''    
class getEmployee(generics.ListCreateAPIView):
    queryset=Employee.objects.all()
    serializer_class=EmployeeSerializer
    
class singleEmployee(generics.RetrieveUpdateDestroyAPIView):
    queryset=Employee.objects.all()
    serializer_class=EmployeeSerializer
    lookup_field="pk"
    
    '''
    
'''    

class EmployeeViewSet(viewsets.ViewSet):
    def list(self,request):
        employee=Employee.objects.all()
        serializer=EmployeeSerializer(employee,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK) 
    
    def create(self,request):
        serializer=EmployeeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        
    def retrieve(self,request,pk=None):
        employee=get_object_or_404(Employee,pk=pk)
        serializer=EmployeeSerializer(employee)
        return Response(serializer.data,status=status.HTTP_200_OK)          
    '''
    
class EmployeeViewSet(viewsets.ModelViewSet):
    queryset=Employee.objects.all()
    serializer_class=EmployeeSerializer
    
    
class BlogView(generics.ListCreateAPIView):
    queryset=Blog.objects.all()
    serializer_class= BlogSerializer
    
class CommentView(generics.ListCreateAPIView):
    queryset=Comment.objects.all()
    serializer_class= CommentSerializer
    
    
    
    
    
    
        
        
           
          
        
