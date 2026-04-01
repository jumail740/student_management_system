from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import login,logout,authenticate
from .models import Students,Task
from django.db.models import Q
# Create your views here.
# def register_view(req):
#     if req.method=="POST":
#         username=req.POST['username']
#         email=req.POST['email']
#         password1=req.POST['password1']
#         password2=req.POST['password2']
        
#         User.objects.create(
#             username=username,
#             email=email,
#             password1=password1,
#             password2=password2
#         )
#         if password1==password2:
#            return redirect('login')
#     return render(req,'register.html')

# def login_view(req):
#     if req.method=='POST':
#         username=req.POST['username']
#         password=req.POST['password']
        
#         user=User.objects.create_user(
#             username=username,
#             password=password
#         )
#         if user:
#             login(req)
#             return redirect('dashboard')
#         else:
#             return redirect('register')
#     return render(req,'login.html')

# def logout_view(req):
#     logout()
#     return redirect('login')
        
        
        

def studentList(req):
    query = req.GET.get('q')

    if query:
        students = Students.objects.filter(
            Q(name__icontains=query) |
            Q(email__icontains=query) |
            Q(course__icontains=query)
        )
    else:
        students = Students.objects.all()
    
    return render(req, 'dashboard.html', {'students': students})


def add_student(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        course = request.POST.get('course')

        Students.objects.create(name=name, email=email, course=course)
        return redirect('students')

    return render(request, 'add_student.html')



   

def edit_student(request, id):
    student = get_object_or_404(Students, id=id)

    if request.method == 'POST':
        student.name = request.POST.get('name')
        student.email = request.POST.get('email')
        student.course = request.POST.get('course')
        student.save()
        return redirect('students')

    return render(request, 'edit_students.html', {'student': student})


def delete_student(request, id):
    student = get_object_or_404(Students, id=id)
    student.delete()
    return redirect('students')


def task_List(req):
    task=Task.objects.all()
    return render(req, 'tasks.html', {'task': task})
    
def add_task(request):
    students = Students.objects.all()
    if request.method == 'POST':
        title = request.POST.get('title')
        desc = request.POST.get('desc')
        status = request.POST.get('status')
        due_date = request.POST.get('due_date')
        student_id = request.POST.get('student')

        Task.objects.create(title=title, desc=desc, status=status, due_date=due_date,student_id=student_id )
        return redirect('tasks')

    return render(request, 'add_tasks.html', {'students': students}) 


def edit_task(request, id):
    task = get_object_or_404(Task, id=id)
    students = Students.objects.all()
    if request.method == 'POST':
        title = request.POST.get('title')
        desc = request.POST.get('desc')
        status = request.POST.get('status')
        due_date = request.POST.get('due_date')
        student_id = request.POST.get('student')
        task.save()
        return redirect('tasks')

    return render(request, 'edit_task.html', {'task': task, 'students': students})


def delete_task(request, id):
    task = get_object_or_404(Task, id=id)
    task.delete()
    return redirect('tasks')