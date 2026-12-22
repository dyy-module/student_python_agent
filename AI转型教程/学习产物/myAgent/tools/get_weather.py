import requests
from openai.types.chat import ChatCompletionToolParam


def get_weather(city: str) -> dict:
    """两步：先地理编码拿经纬度，再查天气。"""
    try:
        # 1. 城市名 → 经纬度
        geo = requests.get(
            "https://geocoding-api.open-meteo.com/v1/search",
            params={"name": city, "count": 1, "language": "zh"},
            timeout=10,
        ).json()
        if not geo.get("results"):
            raise ValueError(f"找不到城市: {city}")
        loc = geo["results"][0]

        # 2. 经纬度 → 天气
        data = requests.get(
            "https://api.open-meteo.com/v1/forecast",
            params={
                "latitude": loc["latitude"],
                "longitude": loc["longitude"],
                "current_weather": True,
                "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum",
                "timezone": "auto",
            },
            timeout=10,
        ).json()

        cur = data["current_weather"]
        return {
            "city": loc["name"],
            "temperature": cur["temperature"],
            "windspeed": cur["windspeed"],
            "weathercode": cur["weathercode"],
            "temp_max": data["daily"]["temperature_2m_max"][0],
            "temp_min": data["daily"]["temperature_2m_min"][0],
        }
    except Exception as err:
        print(err)


get_weather_schema: ChatCompletionToolParam = {
    "type": "function",
    "function": {
        "name": get_weather.__name__,
        "description": "根据 城市名 查询当前天气",
        "parameters": {
            "type": "object",
            "properties": {"city": {"type": "string"}},
            "required": ["city"],
        },
    },
}

if __name__ == "__main__":
    print(get_weather("杭州"))
