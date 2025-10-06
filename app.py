from flask import Flask, jsonify, request, render_template, redirect, url_for
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user

# Inicializa o aplicativo Flask
app = Flask(__name__)
app.config['SECRET_KEY'] = 'uma_chave_secreta_muito_segura'

# Inicializa o Flask-Login
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login_page'

# Nome do arquivo do banco de dados
DATABASE = 'estoque.db'

# Classe para o usuário
class User(UserMixin):
    def __init__(self, id, username, password):
        self.id = id
        self.username = username
        self.password = password
    
    def get_id(self):
        return str(self.id)

# Função para carregar um usuário
@login_manager.user_loader
def load_user(user_id):
    conn = get_db_connection()
    user_data = conn.execute('SELECT * FROM users WHERE id = ?', (user_id,)).fetchone()
    conn.close()
    if user_data:
        return User(id=user_data['id'], username=user_data['username'], password=user_data['password'])
    return None

# Rota para a página de login
@app.route("/")
def login_page():
    if current_user.is_authenticated:
        return redirect(url_for('home'))
    return render_template('login.html')

# Rota para o login
@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    conn = get_db_connection()
    user_data = conn.execute('SELECT * FROM users WHERE username = ?', (username,)).fetchone()
    conn.close()

    if user_data and check_password_hash(user_data['password'], password):
        user = User(id=user_data['id'], username=user_data['username'], password=user_data['password'])
        login_user(user)
        return jsonify({'success': True})

    return jsonify({'success': False, 'message': 'Credenciais inválidas.'}), 401

# Rota para logout
@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login_page'))

# Rota principal (página do sistema)
@app.route("/home")
@login_required
def home():
    return render_template('index.html')

# Rota para registrar um novo usuário (protegida para não ser pública)
@app.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({'message': 'Nome de usuário e senha são obrigatórios.'}), 400

    hashed_password = generate_password_hash(password, method='pbkdf2:sha256')

    try:
        conn = get_db_connection()
        conn.execute('INSERT INTO users (username, password) VALUES (?, ?)', (username, hashed_password))
        conn.commit()
        conn.close()
        return jsonify({'message': 'Usuário registrado com sucesso!'}), 201
    except sqlite3.IntegrityError:
        return jsonify({'message': 'Nome de usuário já existe.'}), 409


# --- Rotas do CRUD (Protegidas) ---
@app.route("/api/produtos", methods=["GET"])
@login_required
def get_produtos():
    conn = get_db_connection()
    produtos = conn.execute('SELECT * FROM produtos').fetchall()
    conn.close()
    return jsonify([dict(produto) for produto in produtos])

@app.route("/api/produtos", methods=["POST"])
@login_required
def add_produto():
    novo_produto = request.get_json()
    conn = get_db_connection()
    conn.execute(
        "INSERT INTO produtos (nome, quantidade, preco) VALUES (?, ?, ?)",
        (novo_produto['nome'], novo_produto['quantidade'], novo_produto['preco'])
    )
    conn.commit()
    conn.close()
    return jsonify({"message": "Produto adicionado com sucesso!"}), 201

@app.route("/api/produtos/<int:id>", methods=["PUT"])
@login_required
def update_produto(id):
    update_data = request.get_json()
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE produtos SET nome = ?, quantidade = ?, preco = ? WHERE id = ?",
        (update_data['nome'], update_data['quantidade'], update_data['preco'], id)
    )
    conn.commit()
    rows_affected = cursor.rowcount
    conn.close()
    if rows_affected > 0:
        return jsonify({"message": "Produto atualizado com sucesso!"})
    return jsonify({"message": "Produto não encontrado!"}), 404

@app.route("/api/produtos/<int:id>", methods=["DELETE"])
@login_required
def delete_produto(id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM produtos WHERE id = ?", (id,))
    conn.commit()
    rows_affected = cursor.rowcount
    conn.close()
    if rows_affected > 0:
        return jsonify({"message": "Produto deletado com sucesso!"})
    return jsonify({"message": "Produto não encontrado!"}), 404

# Função para conectar ao banco de dados
def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

# Função para criar as tabelas
def create_tables():
    conn = get_db_connection()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS produtos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            quantidade INTEGER NOT NULL,
            preco REAL NOT NULL
        )
    ''')
    conn.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

# Cria as tabelas quando o aplicativo inicia
create_tables()

# Executa o aplicativo
if __name__ == "__main__":
    app.run(debug=True)