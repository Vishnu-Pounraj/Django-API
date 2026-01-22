from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import *
from .serializers import *

@api_view(['GET'])
def get_students(request):
    students = Students.objects.all()
    serializer  = StudentsSerializer(students , many=True)
    return Response(serializer.data)


@api_view(['POST'])
def create_students(request):
    serializer = StudentsSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data ,status=status.HTTP_201_CREATED)
    else:
        return Response(serializer.errors , status=status.HTTP_400_BAD_REQUEST)
    
@api_view(['GET','PUT','DELETE'])
def student_detail(request , id):
    try:
        student = Students.objects.get(id = id)
    except Students.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    
    if request.method == 'GET':
        serializer = StudentsSerializer(student)
        return Response (serializer.data , status = status.HTTP_200_OK)
    
    if request.method == 'PUT':
        serializer = StudentsSerializer(student, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data , status= status.HTTP_202_ACCEPTED)
        
        else:
            return Response(serializer.errors ,status = status.HTTP_400_BAD_REQUEST)
        
    elif request.method == 'DELETE':
        student.delete()
        return Response(status= status.HTTP_204_NO_CONTENT)
        





