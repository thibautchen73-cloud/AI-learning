from openai import OpenAI
from dotenv import load_dotenv
import os
import json

from tools import weather, calculator


load_dotenv()


client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)


# 我们提供给LLM的工具列表

tools = [
    {
        "type": "function",
        "function": {
            "name": "weather",
            "description": "查询城市天气",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "城市名称"
                    }
                },
                "required": ["city"]
            }
        }
    }
]


# Python真正拥有的工具

available_tools = {
    "weather": weather,
    "calculator": calculator
}


messages = [
    {
        "role": "user",
        "content": "上海今天天气怎么样？"
    }
]


# 第一次请求LLM

response = client.chat.completions.create(
    model="deepseek-chat",
    messages=messages,
    tools=tools
)


message = response.choices[0].message


# 判断LLM有没有调用工具

if message.tool_calls:


    tool_call = message.tool_calls[0]


    tool_name = tool_call.function.name


    arguments = json.loads(
        tool_call.function.arguments
    )


    print("调用工具:", tool_name)
    print("参数:", arguments)


    # 执行Python函数

    result = available_tools[tool_name](**arguments)


    print("工具结果:", result)


    # 把工具结果加入对话

    messages.append(message)


    messages.append(
        {
            "role": "tool",
            "tool_call_id": tool_call.id,
            "content": result
        }
    )


    # 第二次请求LLM

    final_response = client.chat.completions.create(
        model="deepseek-chat",
        messages=messages
    )


    print(
        final_response
        .choices[0]
        .message
        .content
    )


else:

    print(message.content)