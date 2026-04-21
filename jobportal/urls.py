from django.contrib import admin
from django.urls import path, include
from jobs import views

urlpatterns = [
    path('', views.home, name='home'),
    path('profile/', views.profile, name='profile'),
    path('jobs/find/', views.find_job, name='find_job'),
    path('jobs/<int:job_id>/', views.job_detail, name='job_detail'),   # job detail route
    path('jobs/<int:job_id>/apply/', views.apply_job, name='apply_job'),  # apply route
    path('accounts/', include('django.contrib.auth.urls')),  # login/logout/password reset
    path('signup/', views.signup, name='signup'),
    path('about/', views.about, name='about'),
    path('admin/', admin.site.urls),
]
