from agent.tool_manager import ToolManager


manager = ToolManager()


print(
    manager.get_tools()
)


print(
    manager.functions.keys()
)