from django.urls import path
from jobs import views

urlpatterns = [
    path('', views.home, name='home'),
    path('profile/', views.profile, name='profile'),
    path('jobs/find/', views.find_job, name='find_job'),
    path('jobs/<int:job_id>/', views.job_detail, name='job_detail'),  # ← add this
    path('accounts/', include('django.contrib.auth.urls')),
    path('signup/', views.signup, name='signup'),
    path('about/', views.about, name='about'),
    path('admin/', admin.site.urls),
]
