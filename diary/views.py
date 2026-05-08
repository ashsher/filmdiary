from django.shortcuts import render
from .services import search_movies

# Create your views here.
def home(request):
    return render(request, 'diary/home.html')

def diary_page(request):
    return render(request, 'diary/diary.html')

def about(request):
    return render(request, 'diary/about.html')

def search(request):
    query = request.GET.get('q', '').strip()
    results = search_movies(query) if query else []
    return render(request, 'diary/search.html', {
        'query': query,
        'results': results,
    })
