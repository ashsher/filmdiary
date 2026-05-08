from django.contrib import admin
from .models import Movie, DiaryEntry

# Register your models here.
admin.site.register(Movie)
admin.site.register(DiaryEntry)