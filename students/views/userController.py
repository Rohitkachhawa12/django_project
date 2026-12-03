from django.shortcuts import render, redirect
from ..models.student import Student

def register(request):

    if request.method == 'POST':

        name = request.POST.get('name')
        email = request.POST.get('email')
        mobile = request.POST.get('mobile')

        Student.objects.create(
            name=name,
            email=email,
            mobile=mobile
        )

        return redirect('register')

    return render(request, 'students/register.html')

def Student_data(request):
    students = Student.objects.all()
    return render(request, 'students/userList.html', {'students': students})

def student_edit(request, student_id):
    student = Student.objects.get(id=student_id)

    if request.method == 'POST':
        student.name = request.POST.get('name')
        student.email = request.POST.get('email')
        student.mobile = request.POST.get('mobile')
        student.save()
        return redirect('student_data')

    return render(request, 'students/edit_student.html', {'student': student})

def delete_student_data(request, student_id):
    student = Student.objects.get(id=student_id)
    student.delete()
    return redirect('student_data')