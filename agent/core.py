from memory.database import (
    init_db,
    save_message,
    load_history
)
from openai import OpenAI
from config.settings import API_KEY, BASE_URL, MODEL
from agent.tool_manager import ToolManager
tool_manager = ToolManager()
import json


client = OpenAI(
    api_key=API_KEY,
    base_url=BASE_URL
)


# 工具列表

tools = tool_manager.get_tools()


# Python真实函数


init_db()


messages = load_history()


messages.insert(
    0,
    {
        "role":"system",
        "content":
        """
        你是一个天气智能助手。

        规则：

        1. 用户询问未来7天天气时：
        必须调用forecast工具。

        2. forecast返回数据后：
        必须继续调用weather_chart工具生成温度趋势图。

        3. 不允许说“已生成图片”，除非weather_chart工具已经成功返回文件路径。

        4. 不允许自己编造天气数据。
        """
    }
)


def run_agent(question):

    messages.append(
        {
            "role":"user",
            "content":question
        }
    )

    save_message(
        "user",
        question
    )

    while True:


        response = client.chat.completions.create(

            model=MODEL,

            messages=messages,

            tools=tools

        )


        message = response.choices[0].message


        # 没有工具调用

        if not message.tool_calls:

            messages.append(
                {
                    "role":"assistant",
                    "content":message.content
                 }
            )
            
            save_message(
                "assistant",
                message.content
            )
            
            
            return message.content



        # 保存模型消息

        messages.append(message)



        # 执行工具

        for call in message.tool_calls:


            name = call.function.name


            args = json.loads(
                call.function.arguments
            )


            print(
                "\n调用工具:",
                name,
                args
            )


            result = tool_manager.execute(
                name,
                args
            )



            print(
                "工具返回:",
                result
            )



            messages.append(

                {
                    "role": "tool",

                    "tool_call_id": call.id,

                    "content": str(result)
                }

            )