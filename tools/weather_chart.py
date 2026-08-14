import matplotlib.pyplot as plt
import matplotlib
import numpy as np
from scipy.interpolate import make_interp_spline
import os


# =========================
# 中文字体
# =========================

matplotlib.rcParams['font.sans-serif'] = [
    'Microsoft YaHei'
]

matplotlib.rcParams['axes.unicode_minus'] = False



def create_weather_chart(data):

    """
    根据未来7天天气数据生成温度趋势图

    参数:
    {
        "city":"上海",
        "forecast":[
            {
                "date":"8月13日",
                "temp_max":"33",
                "temp_min":"26"
            }
        ]
    }

    返回:
    图片路径
    """


    city = data["city"]

    forecast = data["forecast"]


    print("绘图数据:")
    print(data)



    # =========================
    # 日期
    # =========================

    dates=[]


    for item in forecast:

        date=item["date"]

        # 兼容 2026-08-13
        if "-" in date:
            date=date[5:]

        dates.append(date)



    # =========================
    # 温度
    # =========================

    max_temp=[]
    min_temp=[]


    for item in forecast:


        # 原始天气API格式

        if "temp_max" in item:


            max_temp.append(
                int(item["temp_max"])
            )

            min_temp.append(
                int(item["temp_min"])
            )


        # Agent整理格式

        elif "high" in item:


            max_temp.append(
                int(item["high"])
            )

            min_temp.append(
                int(item["low"])
            )


        else:

            raise ValueError(
                "天气数据格式错误"
            )



    x=np.arange(len(dates))



    # =========================
    # 曲线平滑
    # =========================


    x_smooth=np.linspace(
        x.min(),
        x.max(),
        300
    )


    max_curve=make_interp_spline(
        x,
        max_temp
    )(x_smooth)


    min_curve=make_interp_spline(
        x,
        min_temp
    )(x_smooth)




    # =========================
    # 创建画布
    # =========================


    plt.figure(
        figsize=(11,6),
        dpi=150
    )



    # =========================
    # 最高温曲线
    # =========================


    plt.plot(
        x_smooth,
        max_curve,
        linewidth=3,
        label="最高温"
    )



    # 最低温曲线

    plt.plot(
        x_smooth,
        min_curve,
        linewidth=3,
        label="最低温"
    )



    # 温度区间填充

    plt.fill_between(
        x_smooth,
        min_curve,
        max_curve,
        alpha=0.15
    )




    # =========================
    # 数据点
    # =========================


    plt.scatter(
        x,
        max_temp,
        s=80
    )


    plt.scatter(
        x,
        min_temp,
        s=80
    )




    # =========================
    # 标注温度
    # =========================


    for i,t in enumerate(max_temp):

        plt.text(
            i,
            t+0.8,
            f"{t}℃",
            ha="center",
            fontsize=10
        )



    for i,t in enumerate(min_temp):

        plt.text(
            i,
            t-1.5,
            f"{t}℃",
            ha="center",
            fontsize=10
        )




    # =========================
    # 坐标
    # =========================


    plt.xticks(
        x,
        dates
    )


    plt.ylabel(
        "温度(℃)"
    )


    plt.title(
        f"{city}未来7天天气趋势"
    )



    plt.grid(
        alpha=0.3
    )


    plt.legend()



    plt.tight_layout()




    # =========================
    # 保存图片
    # =========================


    folder="images"

    if not os.path.exists(folder):

        os.makedirs(folder)



    filename=os.path.join(
        folder,
        f"{city}_weather.png"
    )



    plt.savefig(
        filename,
        bbox_inches="tight"
    )



    plt.close()



    print(
        "图片生成成功:",
        filename
    )



    return filename

# =================================================
# Agent Tool Calling 注册信息
# =================================================


tool_schema = {

    "type": "function",

    "function": {

        "name": "weather_chart",

        "description":
        "根据未来天气预报数据生成温度变化趋势图",

        "parameters": {

            "type": "object",

            "properties": {

                "data": {

                    "type": "object",

                    "description":
                    "包含城市名称和未来天气预测数据"

                }

            },

            "required": [
                "data"
            ]

        }

    }

}


# 给 registry 自动调用

tool_function = create_weather_chart