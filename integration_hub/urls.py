from django.urls import path
from . import views

urlpatterns = [
    path('student/<str:student_id>/', views.get_student_details, name='student_details'),
]