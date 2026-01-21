from django.shortcuts import render,redirect
from .models import *
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.decorators import login_required
# Create your views here.
@login_required
def home(r):
    return render(r,'home.html')


def registation(r):
    if r.method=='POST':
        username=r.POST.get('username')
        email=r.POST.get('email')
        user_type=r.POST.get('user_type')
        image=r.FILES.get('image')
        password=r.POST.get('password')
        confirm_password=r.POST.get('confirm_password')
        
        if password==confirm_password:
            AuthUserModel.objects.create_user(
                username=username,
                email=email,
                user_type=user_type,
                image=image,
                password=password
            )
            return redirect('home')
        
        
    return render(r,'registation.html')


def login_view(r):
    if r.method=='POST':
        username=r.POST.get('username')
        password=r.POST.get('password')
        
        user=authenticate(r,username=username,password=password)
        if user:
            login(r,user)
            return redirect('home')
    return render(r,'login_view.html')
@login_required
def logout_view(r):
    logout(r)
    return redirect('login_view')
@login_required
def changePassword(r):
    user=r.user
    
    if r.method=="POST":
        oldpassword=r.POST.get('oldpassword')
        newpassword=r.POST.get('newpassword')
        cpassword=r.POST.get('cpassword')
        
        if newpassword==cpassword:
            user.set_password(newpassword)
            user.save()
            update_session_auth_hash(r,user)
            return redirect('home')
    return render(r,'changePassword.html')
@login_required
def jobDetiels(r):
    # সব রিক্রুটারদের খুঁজে বের করা (ড্রপডাউনের জন্য)
    recruitors = AuthUserModel.objects.filter(user_type='recruitor')
    
    selected_recruitor_id = r.GET.get('recruitor_id')
    
    if selected_recruitor_id:
        # নির্দিষ্ট রিক্রুটারের জব ফিল্টার করা
        job = jobModel.objects.filter(id=selected_recruitor_id)
    else:
        job = jobModel.objects.all()
    
    context = {
        'job': job,
        'recruitors': recruitors,
        'selected_recruitor_id': selected_recruitor_id
    }
    return render(r, 'job/jobDetiels.html', context)
    
@login_required
def jobAdd(r):
    if r.method=="POST":
        jobModel.objects.create(
            title=r.POST.get('title'),
            description=r.POST.get('description'),
            salary=r.POST.get('salary'),
            location=r.POST.get('location'),
            user=r.user
        )
        return redirect('jobDetiels')
    return render(r,'job/jobAdd.html')
@login_required
def profile(r):
    job_data=[]
    if r.user=='recruitor':
        job_data=jobModel.objects.filter(user=r.user)
        
    return render(r,'profile.html',{'job':job_data})

def profileUpdate(r):...
@login_required
def myjobDelete(r,id):
    jobModel.objects.get(id=id).delete()
    return redirect('profile')