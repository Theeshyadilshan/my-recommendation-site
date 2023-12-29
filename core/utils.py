import pandas as pd
import numpy as np
from home.models import Movie,MovieSuggestion
from django.db.models import Avg

df = pd.read_csv(r'data/clean_data.csv')



def load_movie_data():
    dataset = []

    for i, row in df.iterrows():
        data = {

            "title": row.get('original_title'),
            "vote_count": row.get('vote_count'),
            "vote_average": row.get('vote_average')
        }
        dataset.append(data)
    return dataset

def make_suggestions():
    
    dataset = []
    movies=Movie.objects.all()
    mean_vote_average = movies.aggregate(avg_vote_average=Avg('vote_average'))['avg_vote_average']
    vote_counts = [movie.vote_count for movie in movies]

    # Calculate the 90th percentile (quantile)
    threshold = np.percentile(vote_counts, 90)
    m=threshold
    C=mean_vote_average
    for movie in movies:
        v=movie.vote_count
        R=movie.vote_average
        weighted_average=(R*v+C*m)/(v+m)
        data = {
            "title": movie.title,
            "weighted_average": weighted_average,
        }
        dataset.append(data)
    movies_new=[MovieSuggestion(**x) for x in dataset]
    MovieSuggestion.objects.all().delete()
    MovieSuggestion.objects.bulk_create(movies_new,ignore_conflicts=True)
    print(f'Total movies {MovieSuggestion.objects.count()}')
        
  
    
    

