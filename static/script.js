const form = document.getElementById('product-form');
const productNameInput = document.getElementById('product-name');
const productQuantityInput = document.getElementById('product-quantity');
const productPriceInput = document.getElementById('product-price');
const productIdInput = document.getElementById('product-id');
const submitBtn = document.getElementById('submit-btn');
const tableBody = document.getElementById('product-table').querySelector('tbody');

// Função para buscar e exibir os produtos
async function fetchProducts() {
    const response = await fetch('/api/produtos');
    const products = await response.json();
    
    tableBody.innerHTML = '';
    products.forEach(product => {
        const row = document.createElement('tr');
        row.innerHTML = `
            <td>${product.id}</td>
            <td>${product.nome}</td>
            <td>${product.quantidade}</td>
            <td>R$ ${product.preco.toFixed(2)}</td>
            <td class="action-buttons">
                <button onclick="editProduct(${product.id}, '${product.nome}', ${product.quantidade}, ${product.preco})">Editar</button>
                <button onclick="deleteProduct(${product.id})">Deletar</button>
            </td>
        `;
        tableBody.appendChild(row);
    });
}

// Lógica de edição
function editProduct(id, name, quantity, price) {
    productIdInput.value = id;
    productNameInput.value = name;
    productQuantityInput.value = quantity;
    productPriceInput.value = price;
    submitBtn.textContent = 'Atualizar Produto';
}

// Lógica de deleção
async function deleteProduct(id) {
    if (confirm('Tem certeza que deseja deletar este produto?')) {
        await fetch(`/api/produtos/${id}`, {
            method: 'DELETE'
        });
        await fetchProducts(); // Recarrega a lista
    }
}

// Lógica de adicionar/atualizar
form.addEventListener('submit', async function(event) {
    event.preventDefault();

    const id = productIdInput.value;
    const name = productNameInput.value;
    const quantity = productQuantityInput.value;
    const price = productPriceInput.value;

    const method = id ? 'PUT' : 'POST';
    const url = id ? `/api/produtos/${id}` : '/api/produtos';

    await fetch(url, {
        method: method,
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            nome: name,
            quantidade: quantity,
            preco: price
        })
    });

    // Limpa o formulário e recarrega a tabela
    form.reset();
    productIdInput.value = '';
    submitBtn.textContent = 'Adicionar Produto';
    await fetchProducts();
});

// Lógica de Logout
document.getElementById('logout-btn').addEventListener('click', async function() {
    await fetch('/logout');
    window.location.href = '/';
});

// Carrega os produtos ao iniciar
fetchProducts();