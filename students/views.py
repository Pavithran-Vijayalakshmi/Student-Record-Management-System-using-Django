from rest_framework import generics
from .student import Student
from .serializers import StudentSerializer
from rest_framework.views import APIView


class StudentListCreateAPIView(generics.ListCreateAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

class StudentRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    lookup_field = 'roll_no'

class StudentUpdateAPIView(APIView):
    queryset = Student.objects.all()
    def patch(self, request):
        roll_no = request.query_params.get("roll_no")
        
        student = Student.objects.filter(roll_no = roll_no)
        serializer = StudentSerializer()