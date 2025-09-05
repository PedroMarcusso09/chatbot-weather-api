from chalice import Chalice
from services.llm_service import analyze_message, normal_response
from services.weather_service import get_weather_forecast
from utils.text_utils import normalize_text

app = Chalice(app_name="chatbot-weather-api")

@app.route("/", methods=["GET"])
def index():
    return {"status": "ok", "message": "Chatbot Weather API is running!"}

@app.route("/favicon.ico", methods=["GET"])
def favicon():
    return {}

@app.route("/", methods=["POST"])
def chatbot():
    request = app.current_request
    body = request.json_body

    message = normalize_text(body.get("message", ""))
    analysis = analyze_message(message)

    if analysis.get("is_weather"):
        city = normalize_text(analysis.get("city", "São Paulo"))
        day = analysis.get("day", "hoje")
        forecast = get_weather_forecast(city, day)
        return {"response": forecast}
    else:
        reply = normal_response(message)
        return {"response": reply}
