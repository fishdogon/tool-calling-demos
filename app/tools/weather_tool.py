def get_weather(city: str) -> dict:
    """
    假天气工具：根据城市返回 mock 数据
    """
    mock_weather_data = {
        "北京": {"weather": "晴", "temperature": "26°C", "humidity": "35%"},
        "上海": {"weather": "多云", "temperature": "28°C", "humidity": "60%"},
        "成都": {"weather": "小雨", "temperature": "22°C", "humidity": "85%"},
        "深圳": {"weather": "阵雨", "temperature": "30°C", "humidity": "78%"},
    }

    return mock_weather_data.get(
        city,
        {"weather": "未知", "temperature": "未知", "humidity": "未知"}
    )