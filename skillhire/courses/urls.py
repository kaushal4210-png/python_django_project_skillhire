from django.urls import path
from .views import *

urlpatterns = [
 path('', course_list),
 path('create/', create_course),
 path('edit/<int:id>/', edit_course),
 path('delete/<int:id>/', delete_course_confirm),
 path('delete/<int:id>/confirm/', delete_course),
]
