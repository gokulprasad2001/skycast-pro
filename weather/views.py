from django.shortcuts import render
from .services import get_weather


# Home Page
def home(request):

    city = request.GET.get('city')

    weather_data = None

    if city:
        try:
            weather_data = get_weather(city)
        except Exception:
            weather_data = None

    context = {
        'weather': weather_data
    }

    return render(request, 'weather/index.html', context)


# Dashboard Page
def dashboard(request):

    city = request.GET.get('city', 'London')

    try:
        weather_data = get_weather(city)

        # API returned error
        if weather_data.get("cod") != 200:
            weather_data = None

    except Exception:
        weather_data = None

    context = {
        'weather': weather_data,
        'city': city
    }

    return render(request, 'weather/dashboard.html', context)