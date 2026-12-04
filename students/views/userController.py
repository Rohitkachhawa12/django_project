from django.shortcuts import render, redirect
from ..models.student import Student
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login, logout
from django.views.decorators.http import require_POST


def login_user(request):

    if request.method == 'POST':

        email = request.POST.get('email')
        password = request.POST.get('password')

        # Email se user find karo
        user_obj = User.objects.filter(email=email).first()

        if user_obj:

            # Django ka password authentication
            user = authenticate(request,
                username=user_obj.username,
                password=password
            )

            if user:
                auth_login(request, user)
                return redirect('student_data')

        return render(request, 'students/login.html', {
            'error_message': 'Invalid email or password.'
        })

    return render(request, 'students/login.html')

        
def register(request):

    if request.method == 'POST':

        name = request.POST.get('name')
        email = request.POST.get('email')
        mobile = request.POST.get('mobile')
        password = request.POST.get('password')

        # Name ko first_name aur last_name mein divide karo
        name_parts = name.split(' ', 1)

        first_name = name_parts[0]
        last_name = name_parts[1] if len(name_parts) > 1 else ''

        User.objects.create_user(
            username=email,
            first_name=first_name,
            last_name=last_name,
            email=email,
            password=password
        )
        return redirect('student_data')

    return render(request, 'students/register.html')

def Student_data(request):
    students = User.objects.all()
    return render(request, 'students/userList.html', {'students': students})

def student_edit(request, student_id):
    student = User.objects.get(id=student_id)

    if request.method == 'POST':
        name = request.POST.get('name')

        name_parts = name.split(' ', 1)
        student.first_name = name_parts[0]
        student.last_name = name_parts[1] if len(name_parts) > 1 else ''
        student.username = request.POST.get('email')
        student.email = request.POST.get('email')
        student.save()
        return redirect('student_data')

    return render(request, 'students/edit_student.html', {'student': student})

def delete_student_data(request, student_id):
    student = User.objects.get(id=student_id)
    student.delete()
    return redirect('student_data')

@require_POST
def logout_view(request):

    logout(request)
    return redirect('login')