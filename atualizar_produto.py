import requests
import json

# URL da nossa API para atualizar o produto
# Precisamos definir o ID do produto na URL
id_do_produto = 1
url = f"http://127.0.0.1:5000/api/produtos/{id_do_produto}"

# Dados do produto que vamos atualizar
produto_atualizado = {
    "nome": "Teclado Gamer Novo",
    "quantidade": 45,
    "preco": 400.00
}

# Cabeçalhos da requisição
headers = {
    "Content-Type": "application/json"
}

# Envia a requisição PUT
response = requests.put(url, data=json.dumps(produto_atualizado), headers=headers)

# Verifica a resposta do servidor
if response.status_code == 200:
    print("Produto atualizado com sucesso!")
    print("Resposta do servidor:", response.json())
else:
    print(f"Erro ao atualizar produto. Código de status: {response.status_code}")
    print("Resposta do servidor:", response.text)