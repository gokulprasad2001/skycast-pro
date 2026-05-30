from django.urls import path
from . import views

urlpatterns = [

    path(
        'register/',
        views.register_view,
        name='register'
    ),

    path(
        'login/',
        views.login_view,
        name='login'
    ),

    path(
        'logout/',
        views.logout_view,
        name='logout'
    ),

    path(
        'profile/',
        views.profile_view,
        name='profile'
    ),

    # Save Favorite
    path(
        'save-favorite/',
        views.save_favorite,
        name='save_favorite'
    ),

    # Favorites Page
    path(
        'favorites/',
        views.favorites_view,
        name='favorites'
    ),

]