# AI Weather Agent 🌤️

基于 DeepSeek LLM + Tool Calling + QWeather API 构建的智能天气 Agent。

项目目标：
学习并实践现代 AI Agent 架构，包括：

- LLM Function Calling
- Tool Registry
- Tool Manager
- Memory System
- External API Integration


## Features

### 🌡️ Real-time Weather

支持查询城市当前天气：

- 温度
- 体感温度
- 天气情况
- 湿度
- 风向


### 📅 7-Day Forecast

支持未来7天天气预测：

- 日期
- 白天天气
- 夜间天气
- 最高温
- 最低温


### 📈 Weather Visualization

根据天气预测自动生成温度趋势图。


### 🧠 Conversation Memory

使用 SQLite 保存历史对话。


### 🔧 Dynamic Tool System

通过 Tool Registry 自动发现工具。

新增工具无需修改 Agent 核心代码。


---

# Architecture

