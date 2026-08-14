def weather(city):
    response = requests.get(API_URL)
    return response.json()


def calculator(a, b):
    return a + b


def hotel(city):
    return f"{city}三星酒店价格300元/晚"