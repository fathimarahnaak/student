from django.shortcuts import render
from .serializers import StudentSerializer
from .models import Student
from rest_framework.response import Response
from rest_framework.decorators import api_view
# Create your views here.

@api_view(["GET"])
def all_student(request):
    student_data=Student.objects.all()
    student_serializer_obj=StudentSerializer(student_data,many=True)
    student_json_data=student_serializer_obj.data
    return Response(student_json_data)

@api_view(["GET"])
def single_user(request,id):
    student_data=Student.objects.get(id=id)
    student_serializer_obj=StudentSerializer(student_data,many=False)
    student_json_data=student_serializer_obj.data
    return Response(student_json_data)


