from django.contrib import admin
from .models import *

class MovieAdmin(admin.ModelAdmin):
    search_fields = ('title',) 



class MovieSuggestionAdmin(admin.ModelAdmin):
    list_display = ('title', 'weighted_average')
    ordering = ('-weighted_average',)
# Register your models here.
admin.site.register(Movie,MovieAdmin)
admin.site.register(MovieSuggestion,MovieSuggestionAdmin)