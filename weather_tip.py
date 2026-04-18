# weather_tip.py
# This file calls a free weather API (wttr.in) using the requests library
# It shows the current weather in York and gives a workout tip
# I wrapped everything in try/except so the program still works with no internet

import requests


def get_weather_tip(city="York"):
    # Call the wttr.in API - returns weather data as JSON
    url = f"https://wttr.in/{city}?format=j1"

    try:
        # timeout=5 means wait max 5 seconds before giving up
        response = requests.get(url, timeout=5)

        # status code 200 means the request was successful
        if response.status_code == 200:
            data = response.json()

            # Navigate the JSON dictionary to get temperature and description
            current     = data["current_condition"][0]
            temp_c      = current["temp_C"]
            feels_like  = current["FeelsLikeC"]
            description = current["weatherDesc"][0]["value"]

            # Give a workout tip based on the temperature
            if int(temp_c) >= 15:
                tip = "Great weather for outdoor training today!"
            elif int(temp_c) >= 8:
                tip = "Not bad outside - maybe a run?"
            else:
                tip = "Cold outside - perfect day for the gym!"

            print(f"\n  Weather in {city}: {description}, {temp_c}C "
                  f"(feels like {feels_like}C)")
            print(f"  Tip: {tip}")

        else:
            print("  (Weather unavailable right now)")

    except requests.exceptions.ConnectionError:
        # No internet connection - skip the weather tip quietly
        print("  (No internet connection - weather tip skipped)")
    except requests.exceptions.Timeout:
        print("  (Weather request timed out)")
    except (KeyError, ValueError):
        # JSON had unexpected structure - skip quietly
        print("  (Could not read weather data)")
