import requests

# URL da nossa API para deletar o produto com ID 1
id_do_produto = 1
url = f"http://127.0.0.1:5000/api/produtos/{id_do_produto}"

# Envia a requisição DELETE
response = requests.delete(url)

# Verifica a resposta do servidor
if response.status_code == 200:
    print("Produto deletado com sucesso!")
    print("Resposta do servidor:", response.json())
else:
    print(f"Erro ao deletar produto. Código de status: {response.status_code}")
    print("Resposta do servidor:", response.text)