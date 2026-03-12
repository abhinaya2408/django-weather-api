from django.shortcuts import render
import requests

def index(request):

    weather_data = None
    error = None

    if request.method == "POST":
        city = request.POST.get("city")

        api_key = "b852e9187c34e622fcdf971667333bbc"

        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

        response = requests.get(url)
        data = response.json()

        if data.get("cod") != 200:
            error = "City not found. Please enter a valid city name."
        else:
            weather_data = {
                "city": city,
                "temperature": data["main"]["temp"],
                "humidity": data["main"]["humidity"],
                "wind": data["wind"]["speed"],
                "description": data["weather"][0]["description"]
            }

    return render(request, "index.html", {"weather": weather_data, "error": error})