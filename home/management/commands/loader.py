from typing import Any
from django.core.management.base import BaseCommand, CommandParser
from core import utils as core_utils
from home.models import Movie


class Command(BaseCommand):
    def add_arguments(self, parser: CommandParser):
        parser.add_argument('--add-movies',action='store_true',default=False)
        parser.add_argument('--suggestions',action='store_true',default=False)
 
    def handle(self, *args: Any, **options: Any) :
        add_movies=options.get('add_movies')
        suggestions=options.get('suggestions')

        
        if add_movies:
            movie_dataset=core_utils.load_movie_data()
            movies_new=[Movie(**x) for x in movie_dataset]
            Movie.objects.bulk_create(movies_new,ignore_conflicts=True)
            print(f'Total movies {Movie.objects.count()}')
        if suggestions:
            core_utils.make_suggestions()
