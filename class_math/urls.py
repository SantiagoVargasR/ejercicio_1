from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('students/', views.student_list, name='student_list'),
    path('teachers/', views.teacher_list, name='teacher_list'),
    path('create_students/', views.create_students, name='create_students'),
    path('create_teachers/', views.create_teachers, name='create_teachers'),
]