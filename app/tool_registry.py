from app.tools.weather_tool import get_weather
from app.tools.order_tool import get_order_info
from app.tools.kb_tool import lookup_faq

TOOLS_SCHEMA = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "根据城市名称查询天气信息",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "需要查询天气的城市名称，如北京、上海、成都"
                    }
                },
                "required": ["city"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_order_info",
            "description": "根据订单号查询订单信息",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {
                        "type": "string",
                        "description": "订单号，例如1001、1002、1003"
                    }
                },
                "required": ["order_id"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "lookup_faq",
            "description": "根据用户问题查询常见问题知识库",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "用户提出的问题原文"
                    }
                },
                "required": ["query"]
            }
        }
    }
]

TOOL_FUNCTION_MAP = {
    "get_weather": get_weather,
    "get_order_info": get_order_info,
    "lookup_faq": lookup_faq
}