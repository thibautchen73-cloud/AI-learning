# 一个最简单的 Agent


# Tool：计算工具
def calculator(a, b):
    return a + b


# Agent
def agent(question):

    print("用户问题:", question)

    # Agent 判断应该使用什么工具
    if "加" in question:

        print("Agent: 我发现这是计算任务")
        print("Agent: 调用 calculator 工具")

        result = calculator(10, 20)

        return result

    else:
        return "我不知道"


# 用户输入
answer = agent("帮我计算10加20")


print("Agent回答:", answer)