from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from weather.services import get_weather

from .forms import RegisterForm
from .models import Profile, FavoriteCity, SearchHistory


# =========================
# Register View
# =========================

def register_view(request):

    if request.method == 'POST':

        form = RegisterForm(request.POST)

        if form.is_valid():

            user = form.save()

            # Create profile automatically
            Profile.objects.create(user=user)

            # Login user
            login(request, user)

            return redirect('dashboard')

    else:

        form = RegisterForm()

    return render(request,
                  'accounts/register.html',
                  {'form': form})


# =========================
# Login View
# =========================

def login_view(request):

    if request.method == 'POST':

        form = AuthenticationForm(
            request,
            data=request.POST
        )

        if form.is_valid():

            user = form.get_user()

            login(request, user)

            return redirect('dashboard')

    else:

        form = AuthenticationForm()

    return render(request,
                  'accounts/login.html',
                  {'form': form})


# =========================
# Logout View
# =========================

def logout_view(request):

    logout(request)

    return redirect('home')


# =========================
# Profile Page
# =========================

@login_required
def profile_view(request):

    profile = Profile.objects.get(user=request.user)

    favorites = FavoriteCity.objects.filter(
        user=request.user
    )

    history = SearchHistory.objects.filter(
        user=request.user
    )

    context = {

        'profile': profile,

        'favorites': favorites,

        'history': history

    }

    return render(request,
                  'accounts/profile.html',
                  context)


# =========================
# Save Favorite City
# =========================

@login_required
def save_favorite(request):

    city = request.GET.get('city')

    if city:

        # Avoid duplicates
        exists = FavoriteCity.objects.filter(
            user=request.user,
            city_name=city
        ).exists()

        if not exists:

            FavoriteCity.objects.create(
                user=request.user,
                city_name=city
            )

            messages.success(
                request,
                f'{city} added to favorites'
            )

    return redirect('dashboard')


# =========================
# Favorites Page
# =========================

@login_required
def favorites_view(request):

    favorites = FavoriteCity.objects.filter(
        user=request.user
    )

    weather_cards = []

    for city in favorites:

        weather_data = get_weather(city.city_name)

        weather_cards.append(weather_data)

    context = {

        'weather_cards': weather_cards

    }

    return render(request,
                  'accounts/favorites.html',
                  context)