from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django import forms
from .models import Job

class JobForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = ['title', 'company', 'description']


class CustomUserCreationForm(UserCreationForm):
    mobile = forms.CharField(max_length=15, required=True, help_text="Enter your mobile number")

    class Meta:
        model = User
        fields = ("username", "email", "mobile", "password1", "password2")

def add_job(request):
    if request.method == "POST":
        form = JobForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("find_job")
    else:
        form = JobForm()
    return render(request, "jobs/add_job.html", {"form": form})
