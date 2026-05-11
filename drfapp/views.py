from django.shortcuts import render
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from drfapp.models import Student
from drfapp.serializer import StudentSerializer


# Create your views here.
@api_view(['GET','POST'])
def index(request):
    if request.method=='GET':
        data=Student.objects.all()
        serializer=StudentSerializer(data,many=True)
        return Response(serializer.data)
    if request.method == 'POST':
        serializer=StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)


