from tools import calculator, weather


def agent(question):

    if "天气" in question:

        result = weather("北京")

        return result


    elif "加" in question:

        result = calculator(10,20)

        return result


    else:

        return "我不知道"


answer = agent("北京天气怎么样")

print(answer)