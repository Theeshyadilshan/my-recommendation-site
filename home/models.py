from django.db import models


# Create your models here.
class Movie(models.Model):
    title=models.CharField(max_length=120)
    vote_count=models.IntegerField()
    vote_average=models.FloatField()
    
    def __str__(self):
        return self.title
    
class MovieSuggestion(models.Model):
    title=models.CharField(max_length=120)
    weighted_average=models.FloatField()
    
    def __str__(self):
        return self.title

