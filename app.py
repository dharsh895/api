from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)
WEATHER_API_KEY = "b4ad32a4b7eef4933412d5097de6c663"

@app.route("/")
def home():
    return render_template("index.html")  # Optional: a basic HTML page

@app.route("/get_weather", methods=["POST"])
def get_weather():
    city = request.json.get("city")
    if not city:
        return jsonify({
            "error": "City name is required.",
            "weather": {}
        })

    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": WEATHER_API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()
        weather_info = {
            "city": data["name"],
            "temperature": data["main"]["temp"],
            "condition": data["weather"][0]["description"],
            "humidity": data["main"]["humidity"],
            "wind_speed": data["wind"]["speed"]
        }
        return jsonify({
            "weather": weather_info,
            "error": ""
        })
    except Exception as e:
        return jsonify({
            "error": str(e),
            "weather": {}
        })

if __name__ == "__main__":
    app.run(debug=True)

