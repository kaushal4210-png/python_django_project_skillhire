from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden, JsonResponse
from django.contrib import messages
from .models import Job
from .forms import JobForm
from accounts.models import Profile

def job_list(request):
 jobs = Job.objects.all()
 return render(request,'jobs/job_list.html',{'jobs':jobs})

@login_required
def create_job(request):
 form = JobForm(request.POST or None, request.FILES or None)
 if form.is_valid():
  job = form.save(commit=False)
  job.owner = request.user
  job.save()
  return redirect('/jobs/')
 return render(request,'jobs/job_form.html',{'form':form})

@login_required
def edit_job(request,id):
 job = get_object_or_404(Job,id=id)
 if job.owner != request.user:
  return HttpResponseForbidden()
 form = JobForm(request.POST or None, request.FILES or None, instance=job)
 if form.is_valid():
  form.save()
  return redirect('/jobs/')
 return render(request,'jobs/job_form.html',{'form':form})

@login_required
def delete_job_confirm(request,id):
 job = get_object_or_404(Job,id=id)
 if job.owner != request.user:
  return HttpResponseForbidden()
 return render(request,'jobs/job_confirm_delete.html',{'job':job})

@login_required
def delete_job(request,id):
 job = get_object_or_404(Job,id=id)
 if job.owner != request.user:
  return HttpResponseForbidden()
 job.delete()
 return redirect('/jobs/')

def search_view(request):
 q = request.GET.get('q','')
 jobs = Job.objects.filter(title__icontains=q)
 return JsonResponse({'jobs':[j.title for j in jobs]})
