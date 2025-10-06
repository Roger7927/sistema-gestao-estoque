import requests
import json

url = "http://127.0.0.1:5000/login"

credenciais = {
    "username": "meuusuario",
    "password": "minhasenha123"
}

headers = {
    "Content-Type": "application/json"
}

response = requests.post(url, data=json.dumps(credenciais), headers=headers)

print(response.json())