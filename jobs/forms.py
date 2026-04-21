from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django import forms
from .models import Job
from .models import Profile

class JobForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = ['title', 'company', 'description']

class CustomSignupForm(UserCreationForm):
    name = forms.CharField(max_length=100, required=True)
    mobile = forms.CharField(max_length=15, required=True)

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2", "name", "mobile"]


def add_job(request):
    if request.method == "POST":
        form = JobForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("find_job")
    else:
        form = JobForm()
    return render(request, "jobs/add_job.html", {"form": form})
