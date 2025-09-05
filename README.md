# Chatbot Weather API (Desafio Técnico 20DASH)

API desenvolvida em **Python** com [AWS Chalice](https://github.com/aws/chalice), que funciona como um **chatbot inteligente**:

- Responde perguntas gerais usando a **LLM do Groq**.
- Retorna a **previsão do tempo** para uma cidade (mínima e máxima) usando a **API OpenWeather**.


## Funcionalidades

- ✅ Responde perguntas gerais (história, ciência, cultura, etc.)
- ✅ Detecta quando a mensagem é sobre **clima/tempo**
- ✅ Retorna **mínima e máxima da previsão** em cidades usando a API do OpenWeather
- ✅ API documentada com exemplos de requests/responses
- ✅ Testes unitários com `pytest`


## 🛠️ Stack utilizada

- **Back-end:** Python + AWS Chalice
- **LLM:** Groq API (modelo `meta-llama/llama-4-scout-17b-16e-instruct`)
- **Clima:** OpenWeather API
- **Testes:** pytest
- **Env vars:** python-dotenv

## 📌 Pré-requisitos

- Python 3.11+
- Virtualenv (`venv`)
- Conta e API Key no [Groq](https://console.groq.com/)
- Conta e API Key no [OpenWeather](https://openweathermap.org/)

## 🚀 Instalação e execução local

### Clone o repositório

```bash
  git clone https://github.com/PedroMarcusso09/chatbot-weather-api
```

### Crie e ative um ambiente virtual

```bash
  python -m venv venv
  .\venv\Scripts\activate   # Windows
  source venv/bin/activate  # no Linux/Mac
```

### Instale as dependências:

```bash
  pip install -r requirements.txt
```

### Configure as variáveis de ambiente
Crie um arquivo .env na raiz do projeto com suas chaves:

```bash
GROQ_API_KEY=coloque_sua_chave_groq_aqui
OPENWEATHER_API_KEY=coloque_sua_chave_openweather_aqui
```

### Rode o servidor local
```bash
  chalice local
```

## 📌 Rotas da API

A API possui apenas um endpoint principal:

---

## **POST /**
Recebe uma mensagem do usuário e retorna a resposta do chatbot.  
Dependendo do conteúdo, a resposta pode ser:
- Uma conversa normal (LLM responde).
- A previsão do tempo para a cidade mencionada.

---

### 🔹 Exemplo 1 – Pergunta comum
**Request**
```bash
curl http://127.0.0.1:8000 -s \
  -H "Content-Type: application/json" \
  -d '{"message": "Qual é a capital da Austrália?"}
```
**Response**
```bash
200 OK
{
  "response": "A capital da Austrália é Canberra."
}
```

### 🔹 Exemplo 2 – Pergunta sobre o tempo
**Request**
```bash
curl http://127.0.0.1:8000 -s \
  -H "Content-Type: application/json" \
  -d '{"message": Qual é a temperatura mínima e máxima para amanhã em Avaré?"}
```
**Response**
```bash
200 OK
{
  "response": "A previsão do tempo em Avare amanha é de mínima 13.19 e máxima 20.05 graus."
}
```

## Rodando os testes

Para rodar os testes, rode o seguinte comando

```bash
  pytest -v
```