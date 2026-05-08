import requests
from django.conf import settings

TMDB_BASE = 'https://api.themoviedb.org/3'

def search_movies(query):
    headers = {
        'Authorization': f'Bearer {settings.TMDB_TOKEN}',
        'accept': 'application/json',
    }
    url = f'{TMDB_BASE}/search/multi'
    params = {'query': query, 'include_adult': False}
    response = requests.get(url, headers=headers, params=params, timeout=5)
    response.raise_for_status()
    data = response.json()
    print(data)  # Debugging line to check the API response
    
    results = []
    for item in data.get('results', []):
        if item.get('media_type') not in ('movie', 'tv'):
            continue
        title = item.get('title') or item.get('name')
        date = item.get('release_date') or item.get('first_air_date') or ''
        year = int(date[:4]) if date else None
        poster = item.get('poster_path')
        media_type = item.get('media_type')
        overview = item.get('overview', '')
        results.append({
            'tmdb_id': item['id'],
            'title': title,
            'release_year': year,
            'media_type': media_type,
            'overview': overview,
            'poster_url': f'https://image.tmdb.org/t/p/w200{poster}' if poster else '',
            'genre': ', '.join([str(g) for g in item.get('genre_ids', [])]),
        })
    return results
