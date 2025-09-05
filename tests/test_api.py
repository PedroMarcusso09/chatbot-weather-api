import sys, os, json
from unittest.mock import patch
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from chalice.test import Client
from app import app


def test_pergunta_normal():
    """Teste de pergunta que NÃO é clima (capital da Austrália)."""
    with Client(app) as client, patch("app.normal_response", 
    return_value="A capital da Austrália é Camberra."):
        response = client.http.post(
            "/",
            headers={"Content-Type": "application/json"},
            body=json.dumps
            ({"message": "Qual é a capital da Austrália?"})
        )
        data = response.json_body

        assert response.status_code == 200
        assert "austrália" in data["response"].lower() 
        or "australia" in data["response"].lower()
        assert "camberra" in data["response"].lower()


def test_pergunta_clima():
    """Teste de pergunta de CLIMA (Avaré)."""
    with Client(app) as client, patch("app.get_weather_forecast", 
    return_value="A previsão do tempo em Avaré amanhã é de mínima 13 e máxima 20 graus."):
        response = client.http.post(
            "/",
            headers={"Content-Type": "application/json"},
            body=json.dumps
            ({"message": "Qual é a temperatura mínima e máxima para amanhã em Avaré?"})
        )
        data = response.json_body

        assert response.status_code == 200
        assert "avare" in data["response"].lower() 
        or "avaré" in data["response"].lower()
        assert "mínima" in data["response"].lower()
        assert "máxima" in data["response"].lower()
        assert "graus" in data["response"].lower()
