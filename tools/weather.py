import requests

from config.settings import WEATHER_KEY, WEATHER_HOST




def weather(city):

    """
    查询城市实时天气

    参数:
        city: 城市名称

    返回:
        dict
    """



    # =====================
    # 1. 城市搜索
    # =====================


    geo_url = (
        f"https://{WEATHER_HOST}/geo/v2/city/lookup"
    )


    geo_params = {

        "location": city,

        "key": WEATHER_KEY

    }



    geo_response = requests.get(

        geo_url,

        params=geo_params

    )



    geo_data = geo_response.json()



    if geo_data.get("code") != "200":

        return {

            "error":
            "城市查询失败"

        }




    location_id = (
        geo_data["location"][0]["id"]
    )




    # =====================
    # 2. 查询实时天气
    # =====================



    weather_url = (

        f"https://{WEATHER_HOST}/v7/weather/now"

    )



    weather_params = {

        "location": location_id,

        "key": WEATHER_KEY

    }



    response = requests.get(

        weather_url,

        params=weather_params

    )



    weather_data = response.json()



    if weather_data.get("code") != "200":

        return {

            "error":
            "天气查询失败"

        }





    now = weather_data["now"]




    # =====================
    # 返回给 Agent 的数据
    # =====================


    return {


        "city": city,


        "temperature":

            now["temp"],



        "feels_like":

            now["feelsLike"],



        "weather":

            now["text"],



        "humidity":

            now["humidity"],



        "wind":

            now["windDir"],



        "wind_speed":

            now["windSpeed"]


    }







# =================================================
# Agent Tool Calling 注册信息
# =================================================


tool_schema = {


    "type": "function",


    "function": {


        "name": "weather",


        "description":

        "查询指定城市当前实时天气，包括温度、体感温度、天气状况、湿度和风向",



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

tool_function = weather