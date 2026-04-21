from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from .models import Job, Application
from .forms import CustomSignupForm
from .models import Profile

def home(request):
    # Show the latest 5 jobs on the home page
    jobs = Job.objects.order_by('-posted_at')[:5]
    return render(request, "jobs/home.html", {"jobs": jobs})

def profile(request):
    applications = Application.objects.filter(user=request.user) if request.user.is_authenticated else []
    return render(request, "jobs/profile.html", {"applications": applications})

def find_job(request):
    query = request.GET.get("q")
    jobs = Job.objects.all()
    if query:
        jobs = jobs.filter(title__icontains=query) | jobs.filter(company__icontains=query)
    return render(request, "jobs/find_job.html", {"jobs": jobs, "query": query})

def signup(request):
    if request.method == "POST":
        form = CustomSignupForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.email = form.cleaned_data.get("email")
            user.save()

            # Save profile details
            Profile.objects.create(
                user=user,
                name=form.cleaned_data.get("name"),
                mobile=form.cleaned_data.get("mobile"),
            )

            return redirect("profile")  # adjust to your profile view name
    else:
        form = CustomSignupForm()
    return render(request, "registration/signup.html", {"form": form})


def about(request):
    return render(request, "jobs/about.html")

def job_detail(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    return render(request, "jobs/job_detail.html", {"job": job})

@login_required
def apply_job(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    if request.method == "POST":
        existing = Application.objects.filter(user=request.user, job=job).first()
        if existing:
            messages.info(request, "You have already applied for this job.")
        else:
            Application.objects.create(user=request.user, job=job, status="Applied")
            messages.success(request, "Application submitted successfully.")
        return redirect("home")
    return redirect("job_detail", job_id=job_id)

