from django.urls import path
from .views.userController import login_user, register, Student_data, student_edit, delete_student_data, logout_view

urlpatterns = [
    path('', Student_data, name='home'),
    path('register/', register, name='register'),
    path('login/', login_user, name='login'),
    path('student_data/', Student_data, name='student_data'),
    path('edit_student/<int:student_id>/', student_edit, name='edit_student'),
    path('delete_student/<int:student_id>/', delete_student_data, name='delete_student'),
    path('logout/', logout_view, name='logout')
]