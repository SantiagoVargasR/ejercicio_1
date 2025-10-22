from django.shortcuts import render, redirect
from .models import Student, Teacher
from .forms import InfoStudent, InfoTeacher

# Create your views here.
def home(request):
    return render(request, 'home.html')

def student_list(request):
    students = Student.objects.values()
    return render(request, 'student_list.html', {'students': students})

def teacher_list(request):
    teachers = Teacher.objects.all()
    return render(request, 'teacher_list.html', {'teachers': teachers})

def create_students(request):
    if request.method == 'GET':
        return render(request, 'create_students.html',{'form': InfoStudent()})
    else:
        Student.objects.create(
            name=request.POST['name'],
            age=request.POST['age'],
            grade=request.POST['grade'],
            subject=request.POST['subject'] 
       )
    return redirect('student_list')
        
def create_teachers(request):
    if request.method == 'GET':
        return render(request, 'create_teachers.html',{'form': InfoTeacher()})
    else:
        Teacher.objects.create(
            name_teacher=request.POST['name_teacher'],
            subject=request.POST['subject']
        )
    return redirect('teacher_list')