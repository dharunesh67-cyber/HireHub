from django.shortcuts import render,get_object_or_404, redirect
from .models import JobCategory,Job,JobApplication,ContactMessage,Company
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
# Create your views here.

def home(request):
    return render(request,'home.html')
def about(request):
    return render(request,"about.html")

def jobs(request):
    job_list = Job.objects.all()
    search_query = request.GET.get('search', '')
    job_type = request.GET.get('job_type', '')
    if search_query:
        job_list = job_list.filter(
            job_title__icontains=search_query
        ) | job_list.filter(
            company_name__icontains=search_query
        ) | job_list.filter(
            location__icontains=search_query
        )
    if job_type:
        job_list = job_list.filter(job_type__iexact=job_type)
    return render(request, "jobs.html", {
        'jobs': job_list,
        'search_query': search_query,
        'selected_job_type': job_type
    })

def company(request):
    company_list = Company.objects.all()

    return render(request, 'company.html', {
        'companies': company_list
    })

def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        ContactMessage.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message
        )
        messages.success(
            request,
            'Your message has been sent successfully!'
        )
        return redirect('contact')
    return render(request, 'contact.html')

def categories(request):
    category_list = JobCategory.objects.all()

    return render(request, 'categories.html', {
        'categories': category_list
    })

@login_required(login_url='candidate_login')
def apply_job(request, job_id):

    job = get_object_or_404(Job, id=job_id)

    if request.method == 'POST':

        candidate_name = request.POST.get('candidate_name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        resume = request.FILES.get('resume')

        JobApplication.objects.create(
            job=job,
            candidate_name=candidate_name,
            email=email,
            phone=phone,
            resume=resume
        )

        messages.success(request, 'Your application submitted successfully!')

        return redirect('jobs')

    return render(request, 'apply_job.html', {
        'job': job
    })
def candidate_register(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        messages.success(request, 'Registration successful! Please login.')

        return redirect('candidate_login')

    return render(request, 'candidate_register.html')

def candidate_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )
        if user is not None:
            login(request, user)
            messages.success(request, 'Login successful!')
            next_url = request.POST.get('next') or request.GET.get('next')
            if next_url:
                return redirect(next_url)
            return redirect('jobs')
        else:
            messages.error(request, 'Invalid username or password')
    return render(request, 'candidate_login.html')

def candidate_logout(request):
    logout(request)
    messages.success(request, 'You have logged out successfully!')
    return redirect('candidate_login')

@login_required(login_url='candidate_login')
def apply_job(request, job_id):

    job = get_object_or_404(Job, id=job_id)
    if request.method == 'POST':
        candidate_name = request.POST.get('candidate_name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        resume = request.FILES.get('resume')
        JobApplication.objects.create(
            job=job,
            candidate=request.user,
            candidate_name=candidate_name,
            email=email,
            phone=phone,
            resume=resume
        )
        messages.success(
            request,
            'Your application submitted successfully!'
        )
        return redirect('jobs')
    return render(request, 'apply_job.html', {'job': job})

@login_required
def candidate_dashboard(request):

    return render(request, 'candidate_dashboard.html')

@login_required
def my_applications(request):

    applications = JobApplication.objects.filter(
        candidate=request.user
    ).order_by('-applied_date')

    return render(
        request,
        'my_applications.html',
        {'applications': applications}
    )
@login_required
def candidate_profile(request):

    return render(
        request,
        'candidate_profile.html',
        {'candidate': request.user}
    )
@login_required
def edit_profile(request):

    if request.method == 'POST':

        request.user.first_name = request.POST.get('first_name')
        request.user.last_name = request.POST.get('last_name')
        request.user.email = request.POST.get('email')

        request.user.save()

        messages.success(request, 'Profile updated successfully!')

        return redirect('candidate_profile')

    return render(request, 'edit_profile.html')
