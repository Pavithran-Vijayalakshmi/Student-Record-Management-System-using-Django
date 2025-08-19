from django.urls import path
from .views import StudentListCreateAPIView, StudentRetrieveUpdateDestroyAPIView

urlpatterns = [
    path('', StudentListCreateAPIView.as_view(), name='student-list-create'),
    path('<str:roll_no>/', StudentRetrieveUpdateDestroyAPIView.as_view(), name='student-rud'),
]
