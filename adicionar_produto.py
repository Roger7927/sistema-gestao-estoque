import requests
import json

# URL da nossa API para adicionar produtos
url = "http://127.0.0.1:5000/api/produtos"

# Dados do novo produto que vamos enviar
novo_produto = {
    "nome": "Placa de Vídeo RTX",
    "quantidade": 10,
    "preco": 3200.00
}

# Cabeçalhos da requisição, informando que estamos enviando JSON
headers = {
    "Content-Type": "application/json"
}

# Envia a requisição POST
response = requests.post(url, data=json.dumps(novo_produto), headers=headers)

# Verifica se a requisição foi bem-sucedida
if response.status_code == 201:
    print("Produto adicionado com sucesso!")
    print("Dados do produto:", response.json())
else:
    print(f"Erro ao adicionar produto. Código de status: {response.status_code}")
    print("Resposta do servidor:", response.text)