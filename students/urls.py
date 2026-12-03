from django.urls import path
from .views.userController import register, Student_data, student_edit, delete_student_data

urlpatterns = [
    path('register/', register, name='register'),
    path('student_data/', Student_data, name='student_data'),
    path('edit_student/<int:student_id>/', student_edit, name='edit_student'),
    path('delete_student/<int:student_id>/', delete_student_data, name='delete_student')
]