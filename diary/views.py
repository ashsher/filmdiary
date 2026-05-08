from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request, 'diary/home.html')

def diary_page(request):
    return render(request, 'diary/diary.html')

def about(request):
    return render(request, 'diary/about.html')
