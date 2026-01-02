from django.urls import path
from .views import *

urlpatterns = [
 path('', job_list),
 path('create/', create_job),
 path('edit/<int:id>/', edit_job),
 path('delete/<int:id>/', delete_job_confirm),
 path('delete/<int:id>/confirm/', delete_job),
]
