from openai import OpenAI
from dotenv import load_dotenv
import os
import json

from tools import weather, calculator, hotel


load_dotenv()


client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)


# 工具描述

tools = [
    {
        "type": "function",
        "function": {
            "name": "weather",
            "description": "查询天气",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string"
                    }
                },
                "required": ["city"]
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "hotel",
            "description": "查询酒店价格",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string"
                    }
                },
                "required": ["city"]
            }
        }
    }
]


# Python真实函数

available_tools = {
    "weather": weather,
    "hotel": hotel,
    "calculator": calculator
}


messages = [
    {
        "role": "user",
        "content":
        "帮我规划上海旅行，需要天气和酒店信息"
    }
]


# Agent Loop

while True:

    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=messages,
        tools=tools
    )


    message = response.choices[0].message


    # 没有工具调用
    if not message.tool_calls:

        print("\n最终答案:")
        print(message.content)
        break


    # 有工具调用

    messages.append(message)


    for tool_call in message.tool_calls:

        name = tool_call.function.name

        args = json.loads(
            tool_call.function.arguments
        )


        print(
            "调用工具:",
            name,
            args
        )


        result = available_tools[name](**args)


        print(
            "结果:",
            result
        )


        messages.append(
            {
                "role":"tool",
                "tool_call_id":
                    tool_call.id,
                "content":
                    result
            }
        )