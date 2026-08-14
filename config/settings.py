import os
from dotenv import load_dotenv


load_dotenv()

# LLM

API_KEY = os.getenv(
    "DEEPSEEK_API_KEY"
)

BASE_URL = "https://api.deepseek.com"


MODEL = "deepseek-chat"



# Weather

WEATHER_KEY = os.getenv(
    "QWEATHER_KEY"
)


WEATHER_HOST = (
    "kn6hf2hka6.re.qweatherapi.com"
)