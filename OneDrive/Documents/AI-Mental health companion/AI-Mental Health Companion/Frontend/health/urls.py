from django.urls import path
from . import views 

urlpatterns = [
    path('home/', views.home, name='home'),
    path('login/', views.login, name='login'),
    path('exercises/', views.exercises_, name='exercises'),
    path('lessons/', views.lessons, name='lessons'),
    path('more/', views.more, name='more'),
    path('quiz/', views.quiz, name='quiz'),
    path('mood/', views.mood, name='mood'),
    path('dashboard/', views.dashboard, name='dashboard'),
]