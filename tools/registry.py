import os
import importlib


TOOLS = []
FUNCTIONS = {}



def register_tool(
    schema,
    function
):

    TOOLS.append(schema)

    FUNCTIONS[
        schema["function"]["name"]
    ] = function




def load_tools():

    tool_dir = os.path.dirname(__file__)


    for file in os.listdir(tool_dir):

        if (
            file.endswith(".py")
            and file not in [
                "registry.py",
                "__init__.py"
            ]
        ):

            module_name = file[:-3]


            module = importlib.import_module(
                f"tools.{module_name}"
            )


            if hasattr(module,"tool_schema"):

                register_tool(
                    module.tool_schema,
                    module.tool_function
                )


    return TOOLS, FUNCTIONS