from tools.registry import load_tools


class ToolManager:


    def __init__(self):

        self.tools, self.functions = load_tools()



    def get_tools(self):

        return self.tools



    def execute(
        self,
        name,
        args
    ):

        if name not in self.functions:

            return {
                "error":
                f"工具 {name} 不存在"
            }


        function = self.functions[name]


        result = function(
            **args
        )


        return result