import os
import requests
import json
from dotenv import load_dotenv 

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"

def analyze_message(message: str) -> dict:
    prompt = f"""
    Você é um analisador de intenções. O usuário escreveu: "{message}".

    Responda SOMENTE em JSON válido no seguinte formato:
    {{
      "is_weather": true/false,
      "city": "nome da cidade ou vazio",
      "day": "hoje, amanhã ou vazio"
    }}

    Se o usuário mencionar palavras como 'clima', 'chuva', 'chover', 'temperatura', 'graus', 'mínima', 'máxima',
    SEMPRE considere "is_weather": true.
    """

    try:
        response = requests.post(
            GROQ_URL,
            headers={"Authorization": f"Bearer {GROQ_API_KEY}"},
            json={
                "model": "meta-llama/llama-4-scout-17b-16e-instruct",
                "messages": [{"role": "user", "content": prompt}],
                "temperature": 0.2,
            },
        )
        data = response.json()
        content = data["choices"][0]["message"]["content"].strip()
        return json.loads(content)
    except Exception as e:
        print("ERROR analyze_message:", e)

    keywords = ["chuva", "chover", "temperatura", "graus", "clima", "tempo", "mínima", "máxima"]
    days = ["hoje", "amanha"]

    lower_msg = message.lower()
    if any(word in lower_msg for word in keywords):
        return {
            "is_weather": True,
            "city": message.split()[-1],  
            "day": next((d for d in days if d in lower_msg), "hoje"),
        }

    return {"is_weather": False, "city": None, "day": None}


def normal_response(message: str) -> str:
    try:
        response = requests.post(
            GROQ_URL,
            headers={"Authorization": f"Bearer {GROQ_API_KEY}"},
            json={
                "model": "meta-llama/llama-4-scout-17b-16e-instruct",
                "messages": [
                    {"role": "system", "content": "Responda de forma curta e direta."},
                    {"role": "user", "content": message},
                ],
                "temperature": 0.7,
                "max_tokens": 50,
            },
        )
        data = response.json()

        return data["choices"][0]["message"]["content"].strip()
    except Exception as e:
        print("ERROR normal_response:", e)
        return "Desculpe, não consegui gerar uma resposta agora."
