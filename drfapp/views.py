from django.http import HttpResponse, Http404
from django.shortcuts import render
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import status, generics, viewsets, filters
from rest_framework.authtoken.models import Token
from rest_framework.decorators import api_view, permission_classes
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from drfapp.models import Student, Teacher, Employee, Complaints
from drfapp.serializer import StudentSerializer, TeacherSerializer, EmployeeSerializer, ComplaintSerializer, \
    RegisterSerializer, LoginSerializer


# function based view
# Create your views here.

# authentication
@api_view(['POST'])
@permission_classes([AllowAny])
def register(request):
    serializers=RegisterSerializer(data=request.data)
    if serializers.is_valid():
        user=serializers.save()
        token=Token.objects.create(user=user)
        return Response({
            "message":"user registered successfully",
            "token":token.key
        },status=status.HTTP_201_CREATED)
    return Response(serializers.errors,status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([AllowAny])
def login(request):
    serializers=LoginSerializer(data=request.data)
    if serializers.is_valid():
        user=serializers.validated_data['user']
        token,created=Token.objects.get_or_create(user=user)
        return Response({
            "message":"login successful",
            "token":token.key
        })
    return Response(serializers.errors,status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def index(request):
    if request.method == 'GET':
        data = Student.objects.all()
        serializer = StudentSerializer(data, many=True)
        return Response(serializer.data)
    if request.method == 'POST':
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
def student_details(request, id):
    try:
        snippet = Student.objects.get(id=id)
    except Student.DoesNotExist:
        return HttpResponse(status=404)
    if request.method == 'GET':
        serializer = StudentSerializer(snippet)
        return Response(serializer.data)
    elif request.method == 'PUT':
        serializer = StudentSerializer(snippet, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return HttpResponse(status=400)
    elif request.method == 'DELETE':
        snippet.delete()
        return HttpResponse(status=204)




# class based view


class SnippetsList(APIView):
    def get(self, request):
        snippets = Teacher.objects.all()
        serializer = TeacherSerializer(snippets, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = TeacherSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class SnippetsDetails(APIView):
    def get_object(self, id):
        try:
            return Teacher.objects.get(id=id)
        except Teacher.DoesNotExist:
            raise Http404

    def get(self, request, id, format=None):
        snippet = self.get_object(id)
        serializer = TeacherSerializer(snippet)
        return Response(serializer.data)

    def put(self, request, id, format=None):
        snippet = self.get_object(id)
        serializer = TeacherSerializer(snippet, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, id, format=None):
        snippet = self.get_object(id)
        snippet.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# using generic class based view
class SnippetAdd(generics.ListCreateAPIView):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer


class SnippetUpdate(generics.RetrieveUpdateDestroyAPIView):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer


class UserViewSet(viewsets.ModelViewSet):
    serializer_class = ComplaintSerializer
    queryset = Complaints.objects.all()
    pagination_class = PageNumberPagination
    # filter_backends = [DjangoFilterBackend]
    # filterset_fields=['name','subject']
    filter_backends = [filters.SearchFilter]
    search_fields = ['name', 'subject']
