import requests
import os
from dotenv import load_dotenv


load_dotenv()


KEY = os.getenv("QWEATHER_KEY")

HOST = "kn6hf2hka6.re.qweatherapi.com"



def forecast(city):

    # 查询城市ID

    city_url = f"https://{HOST}/geo/v2/city/lookup"


    params = {
        "location": city,
        "key": KEY
    }


    r = requests.get(
        city_url,
        params=params
    )


    data = r.json()


    if "location" not in data:
        return {
            "error":"城市不存在"
        }


    location_id = data["location"][0]["id"]



    # 查询7天天气

    url = f"https://{HOST}/v7/weather/7d"


    params = {
        "location":location_id,
        "key":KEY
    }


    r = requests.get(
        url,
        params=params
    )


    data = r.json()


    if "daily" not in data:
        return {
            "error":"天气查询失败"
        }


    result=[]


    for day in data["daily"]:

        result.append({

            "date":day["fxDate"],

            "weather_day":
            day["textDay"],

            "weather_night":
            day["textNight"],

            "temp_min":
            day["tempMin"],

            "temp_max":
            day["tempMax"]

        })


    return {
        "city":city,
        "forecast":result
    }

# =================================================
# Agent Tool Calling 注册信息
# =================================================


tool_schema = {

    "type": "function",

    "function": {

        "name": "forecast",

        "description":
        "查询指定城市未来7天天气预报，包括每天日期、天气情况、最高温和最低温",

        "parameters": {

            "type": "object",

            "properties": {

                "city": {

                    "type": "string",

                    "description":
                    "城市名称，例如上海、北京、杭州"

                }

            },

            "required": [
                "city"
            ]

        }

    }

}


# 给 registry 自动调用

tool_function = forecast