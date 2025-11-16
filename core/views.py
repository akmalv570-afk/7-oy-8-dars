from .models import Student
from django.shortcuts import get_object_or_404
from .serializer import StudentSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.request import Request
from rest_framework import status
from rest_framework.filters import SearchFilter
from django.db.models import Q



# class EmployeeView(APIView):
#     def get(self,request:Request):
#         employee = Employee.objects.filter(salary__gte=1)
#         serializer = EmployeeSerializer(employee,many = True)
#         return Response(serializer.data)
    
#     def post(self,request:Request):
#         serializer = EmployeeSerializer(data = request.data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(serializer.data,status=status.HTTP_201_CREATED)

class StudentView(APIView):
    def get(self,request:Request,pk=None):
        if pk:
            student = get_object_or_404(Student,pk=pk)
            serializer = StudentSerializer(student)   
            return Response(serializer.data)
        
        students = Student.objects.all()
        
        search = request.query_params.get('search',None)
        if search:
            students = students.filter(Q(name__icontains = search)|Q(subject__icontains = search))
        
        score_lte = self.request.query_params.get('score_lte')
        if score_lte:
            students = students.filter(score__lte=score_lte)

        score_gte = self.request.query_params.get('score_gte')
        if score_gte:
            students = students.filter(score__gte = score_gte)
        
        score = self.request.query_params.get('score')
        if score:
            students = students.filter(score= score)

        serializer = StudentSerializer(students,many=True)
        return Response(serializer.data)        

    
    def post(self,request:Request):
        serializer = StudentSerializer(data = request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data,status=status.HTTP_201_CREATED)
    
    def put(self,request:Request,pk):
        student = get_object_or_404(Student,pk=pk)
        serializer = StudentSerializer(student,data = request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)
    
    def patch(self,request:Request,pk):
        student = get_object_or_404(Student,pk=pk)
        serializer = StudentSerializer(student,data = request.data,partial = True)
        serializer.is_valid(raise_exception=True)
        serializer.save()   
        return Response(serializer.data)

    def delete(self,request:Request,pk):
        student = get_object_or_404(Student,pk=pk)
        student.delete()
        return Response({"message":"Ochirildi"})
    

    
    

        


    