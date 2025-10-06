document.getElementById('login-form').addEventListener('submit', async function(event) {
    event.preventDefault();

    const username = document.getElementById('username').value;
    const password = document.getElementById('password').value;
    const message = document.getElementById('message');

    const response = await fetch('/login', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ username, password })
    });

    const data = await response.json();
    
    if (response.ok) {
        window.location.href = '/home';
    } else {
        message.textContent = data.message || 'Credenciais inválidas.';
        message.style.color = 'red';
    }
});

document.getElementById('register-link').addEventListener('click', async function(event) {
    event.preventDefault();

    const username = prompt("Digite o nome de usuário para registrar:");
    const password = prompt("Digite a senha para registrar:");

    if (!username || !password) {
        alert("Nome de usuário e senha não podem ser vazios.");
        return;
    }

    const response = await fetch('/register', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ username, password })
    });

    const data = await response.json();
    alert(data.message);
});