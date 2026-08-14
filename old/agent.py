from tools import calculator, weather


tools = {
    "calculator": calculator,
    "weather": weather
}


def run_agent(question):

    print("用户:", question)

    # 模拟LLM判断
    if "天气" in question:

        tool = "weather"

        result = tools[tool]("北京")

        return result


    elif "加" in question:

        tool = "calculator"

        result = tools[tool](10,20)

        return result


    else:
        return "不知道"


answer = run_agent(
    "北京天气怎么样"
)

print("Agent:", answer)