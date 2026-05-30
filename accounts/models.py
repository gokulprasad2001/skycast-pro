from django.db import models
from django.contrib.auth.models import User


# User Profile
class Profile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    profile_image = models.ImageField(
        upload_to='profiles/',
        default='default.png'
    )

    dark_mode = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.username


# Favorite Cities
class FavoriteCity(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    city_name = models.CharField(max_length=100)

    added_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.city_name


# Search History
class SearchHistory(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    city_name = models.CharField(max_length=100)

    searched_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.city_name