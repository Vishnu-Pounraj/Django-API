from django.urls import path
# from .import views
from .views import get_students , create_students , student_detail

urlpatterns = [
    path('' , get_students , name="students"),
    path('add_student/' , create_students , name="add_student"),
    path('student/<int:id>' , student_detail , name="student_detail"),
]

print(urlpatterns)