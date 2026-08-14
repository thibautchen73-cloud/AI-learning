import requests


key = "1582cbac66054649907e888a162b8303"

host = "kn6hf2hka6.re.qweatherapi.com"


url = f"https://{host}/v7/weather/now"


params = {
    "location": "101020100",
    "key": key
}


r = requests.get(
    url,
    params=params
)


print("请求地址:", r.url)
print("状态码:", r.status_code)
print("返回内容:", r.text)