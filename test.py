import requests

url = "http://localhost:5678/webhook-test/ai-dashboard"

data = {
    "query": "show revenue by region"
}

response = requests.post(url, json=data)

print(response.text)