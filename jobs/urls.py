from django.conf.urls.i18n import urlpatterns
from django.urls import path,include
from .import views

urlpatterns = [
    path('',views.home,name='home'),
    path('about',views.about,name='about'),
    path('jobs',views.jobs,name='jobs'),
    path('company',views.company,name='company'),
    path('contact', views.contact, name='contact'),
    path('categories/', views.categories, name='categories'),
    path('apply-job/<int:job_id>/', views.apply_job, name='apply_job'),
    path('register/', views.candidate_register, name='candidate_register'),
    path('login/', views.candidate_login, name='candidate_login'),
    path('logout/', views.candidate_logout, name='candidate_logout'),
    path('candidate-dashboard/', views.candidate_dashboard, name='candidate_dashboard'),
    path('my-applications/',views.my_applications,name='my_applications'),
    path('candidate-profile/',views.candidate_profile,name='candidate_profile'),
    path('edit-profile/',views.edit_profile,name='edit_profile'),
]
