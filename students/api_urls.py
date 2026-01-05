from django.urls import path
from . import api_views

urlpatterns = [
    path('students/', api_views.StudentListCreateAPI.as_view(), name='student-list-create'),
    path('students/<int:pk>/', api_views.StudentDetailAPI.as_view(), name='student-detail'),
]
