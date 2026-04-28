from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('login/', views.login_view, name='login'),
    path('signup/', views.signup_view, name='signup'),
    path('logout/', views.logout_view, name='logout'),

    path('dashboard/', views.dashboard, name='dashboard'),

    path('create/', views.create_resume, name='create_resume'),
    path('resume/<int:pk>/', views.view_resume, name='view_resume'),
    path('edit/<int:pk>/', views.edit_resume, name='edit_resume'),
    path('delete/<int:pk>/', views.delete_resume, name='delete_resume'),
]