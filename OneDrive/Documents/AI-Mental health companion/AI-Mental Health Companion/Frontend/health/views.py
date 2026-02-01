from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def home(request):
	return render(request, 'home.html')
def login(request):
	return render(request, 'login.html')	
def exercises_(request):
	return render(request, 'exercises.html')
def lessons(request):
	return render(request, 'lessons.html')
def more(request):
	return render(request, 'more.html')
def quiz(request):
	return render(request, 'quiz.html')
def mood(request):
	return render(request, 'mood.html')
def dashboard(request):
	return render(request, 'dashboard.html')
