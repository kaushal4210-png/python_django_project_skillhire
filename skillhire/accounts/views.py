from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Profile
from django.contrib.auth import logout
from django.shortcuts import redirect


def register_view(request):
 form = UserCreationForm(request.POST or None)
 if form.is_valid():
  user = form.save()
  Profile.objects.create(user=user)
  login(request, user)
  messages.success(request, "Account created")
  return redirect('/dashboard/')
 return render(request,'accounts/register.html',{'form':form})

@login_required
def profile_view(request):
 profile = Profile.objects.get(user=request.user)
 if request.POST and request.FILES:
  profile.resume = request.FILES['resume']
  profile.save()
  messages.success(request,"Resume uploaded")
 return render(request,'accounts/profile.html',{'profile':profile})
def logout_view(request):
    logout(request)
    return redirect('/')

@login_required
def profile_view(request):
    profile, created = Profile.objects.get_or_create(user=request.user)

    if request.method == 'POST' and request.FILES:
        profile.resume = request.FILES.get('resume')
        profile.save()
        messages.success(request, "Resume uploaded successfully")

    return render(request, 'accounts/profile.html', {'profile': profile})
