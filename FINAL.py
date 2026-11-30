import requests
if __name__ == '__main__':
    while True:
        key = "cb8cfa075df28fb451a06dde543cff51"
        city = input("Please enter the city you would like to look at the forecast for: ").strip()
        state = input("Enter 2-letter state abbreviation (or press enter if city is outside of the U.S.): ").strip()
        day = input("Please enter the date, today or within the next 6 days, you'd like to review the forecast for (YYYY-MM-DD): ").strip()
        if state:
            location_query = f"{city},{state},US"
        else:
            location_query = city
        base = "https://api.openweathermap.org/data/2.5/forecast"
        url = f"{base}?q={location_query}&appid={key}&units=imperial"
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            found = False
            for item in data["list"]:
                if item["dt_txt"].startswith(day):
                    time = item["dt_txt"].split(" ")[1]
                    temp = item["main"]["temp"]
                    desc = item["weather"][0]["description"]
                    print(f"{day} at {time} -> {temp}°F, {desc}")
                    found = True
            if not found:
                print("No forecast found for that date (must be formatted properly (YYYY-MM-DD with dashes) and within the next 6 days).")
        else:
            print("City not found")
