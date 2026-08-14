from tools.weather_forecast import forecast
from tools.weather_chart import create_weather_chart


data = forecast("杭州")


file = create_weather_chart(data)


print(file)