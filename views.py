# import requests
# from django.shortcuts import render

# API_KEY = "907ddb47390669104664ee7110658066"

# def home(request):
#     weather_data = None
#     error = None

#     if request.method == "POST":
#         city = request.POST.get("city")

#         if not city:
#             city = "Delhi"

#         url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

#         try:
#             response = requests.get(url)
#             data = response.json()

#             print(data)  # 🔥 DEBUG

#             if str(data.get("cod")) == "200":

#                 weather_data = {
#                     "city": data.get("name"),
#                     "country": data.get("sys", {}).get("country"),
#                     "temp": data.get("main", {}).get("temp"),
#                     "humidity": data.get("main", {}).get("humidity"),
#                     "weather": data.get("weather", [{}])[0].get("description"),
#                     "wind": data.get("wind", {}).get("speed"),
#                     "icon": data.get("weather", [{}])[0].get("icon"),
#                 }

#             else:
#                 error = data.get("message", "City not found!")
                
#             print(data)

#         except Exception as e:
#             print(e)
#             error = "Network error!"

#     return render(request, "index.html", {
#         "weather": weather_data,
#         "error": error
#     })
    
    
# import requests
# from django.shortcuts import render

# API_KEY = "907ddb47390669104664ee7110658066"

# def home(request):
#     weather_data = None
#     error = None

#     # Default city
#     city = "Delhi"

#     # If user submits form, override city
#     if request.method == "POST":
#         city = request.POST.get("city") or "Delhi"

#     url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

#     try:
#         response = requests.get(url)
#         data = response.json()

#         print(data)  # ✅ debug in terminal (IMPORTANT)

#         if data.get("cod") == 200:
#             weather_data = {
#                 "city": data.get("name"),
#                 "country": data.get("sys", {}).get("country"),
#                 "temp": data.get("main", {}).get("temp"),
#                 "humidity": data.get("main", {}).get("humidity"),
#                 "weather": data.get("weather", [{}])[0].get("description"),
#                 "wind": data.get("wind", {}).get("speed"),
#                 "icon": data.get("weather", [{}])[0].get("icon"),
#             }
#         else:
#             error = data.get("message", "City not found!")
            
        

#     except Exception as e:
#         print(e)
#         error = "Network error!"

#     return render(request, "index.html", {
#         "weather": weather_data,
#         "error": error
#     })
    
import requests
from django.shortcuts import render

API_KEY = "907ddb47390669104664ee7110658066"

def home(request):
    weather_data = None
    error = None

    if request.method == "POST":
        city = request.POST.get("city")
        lat = request.POST.get("lat")
        lon = request.POST.get("lon")

        # 🔥 If location provided → use lat/lon
        if lat and lon:
            url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API_KEY}&units=metric"
        
        # Otherwise use city
        else:
            if not city:
                city = "Delhi"

            url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

        try:
            response = requests.get(url)
            data = response.json()

            print(data)

            if str(data.get("cod")) == "200":
                weather_data = {
                    "city": data.get("name"),
                    "country": data.get("sys", {}).get("country"),
                    "temp": data.get("main", {}).get("temp"),
                    "humidity": data.get("main", {}).get("humidity"),
                    "weather": data.get("weather", [{}])[0].get("description"),
                    "wind": data.get("wind", {}).get("speed"),
                    "icon": data.get("weather", [{}])[0].get("icon"),
                }
            else:
                error = data.get("message", "City not found!")

        except:
            error = "Network error!"

    return render(request, "index.html", {
        "weather": weather_data,
        "error": error
    })



    


    