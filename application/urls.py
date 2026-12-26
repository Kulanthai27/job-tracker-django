from django.urls import path
from .import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('',views.job_list, name='job_list'),
    path('add/',views.add_job, name='add_job'),
    path('edit/<int:id>/',views.edit_job,name='edit_job'),
    path('delete/<int:id>/',views.delete_job, name='delete_job'),
    path('signup/',views.signup, name='signup'),
    path('login/',auth_views.LoginView.as_view(template_name='application/login.html'), name='login'),
    path('logout/',auth_views.LogoutView.as_view(),name='logout'),
    ]