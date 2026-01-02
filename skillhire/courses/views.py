from django.shortcuts import render

# Create your views here.
from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from .models import Course
from .forms import CourseForm

def course_list(request):
 courses = Course.objects.all()
 return render(request,'courses/course_list.html',{'courses':courses})

@login_required
def create_course(request):
 form = CourseForm(request.POST or None, request.FILES or None)
 if form.is_valid():
  course = form.save(commit=False)
  course.owner = request.user
  course.save()
  return redirect('/courses/')
 return render(request,'courses/course_form.html',{'form':form})

@login_required
def edit_course(request,id):
 course = get_object_or_404(Course,id=id)
 if course.owner != request.user:
  return HttpResponseForbidden()
 form = CourseForm(request.POST or None, request.FILES or None, instance=course)
 if form.is_valid():
  form.save()
  return redirect('/courses/')
 return render(request,'courses/course_form.html',{'form':form})

@login_required
def delete_course_confirm(request,id):
 course = get_object_or_404(Course,id=id)
 if course.owner != request.user:
  return HttpResponseForbidden()
 return render(request,'courses/course_confirm_delete.html',{'course':course})

@login_required
def delete_course(request,id):
 course = get_object_or_404(Course,id=id)
 if course.owner != request.user:
  return HttpResponseForbidden()
 course.delete()
 return redirect('/courses/')
