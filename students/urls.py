from django.urls import path
from .views import StudentListCreateAPIView, StudentRetrieveUpdateDestroyAPIView

urlpatterns = [
    path('student/', StudentListCreateAPIView.as_view(), name='student-list-create'),
    path('student/', StudentRetrieveUpdateDestroyAPIView.as_view(), name='student-rud'),
    
]
