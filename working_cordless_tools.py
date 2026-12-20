"""Compatibility accessor for callers of the former Python declarations."""
from working_tool_declarations import get_tools


def cordless_tools(**kwargs):
    platform = kwargs.get("platform", "18_volt_dewalt_xr")
    tools = []
    for tool in get_tools(**kwargs):
        if platform in tool.get("battery_platforms", []) + tool.get("reported_battery_platforms", []):
            tools.append(tool)
    return tools
