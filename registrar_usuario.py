import requests
import json

url = "http://127.0.0.1:5000/register"

novo_usuario = {
    "username": "meuusuario",
    "password": "minhasenha123"
}

headers = {
    "Content-Type": "application/json"
}

response = requests.post(url, data=json.dumps(novo_usuario), headers=headers)

print(response.json())