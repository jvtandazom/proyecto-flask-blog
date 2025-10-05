from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from flask_mysqldb import MySQL
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

# CONFIGURACIÓN MYSQL
mysql = MySQL(app)

# CONFIGURACIÓN LOGIN
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

class User(UserMixin):
    def __init__(self, id, username, email):
        self.id = id
        self.username = username
        self.email = email

@login_manager.user_loader
def load_user(user_id):
    # Cargar usuario desde la base de datos
    return User(1, 'admin', 'admin@blog.com')

# RUTAS PRINCIPALES
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        # Lógica de autenticación aquí
        return redirect(url_for('dashboard'))
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        # Lógica de registro aquí
        return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/dashboard')
@login_required
def dashboard():
    return render_template('dashboard.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))

# RUTAS CRUD PARA POSTS
@app.route('/posts/create', methods=['POST'])
@login_required
def create_post():
    title = request.form['title']
    content = request.form['content']
    category_id = request.form['category_id']
    # Lógica para crear post
    return redirect(url_for('dashboard'))

@app.route('/posts/<int:post_id>/edit', methods=['POST'])
@login_required
def edit_post(post_id):
    title = request.form['title']
    content = request.form['content']
    category_id = request.form['category_id']
    # Lógica para editar post
    return redirect(url_for('dashboard'))

@app.route('/posts/<int:post_id>/delete', methods=['POST'])
@login_required
def delete_post(post_id):
    # Lógica para eliminar post
    return redirect(url_for('dashboard'))

# RUTAS CRUD PARA CATEGORÍAS
@app.route('/categories')
@login_required
def categories():
    return "Gestión de categorías"

@app.route('/categories/create', methods=['POST'])
@login_required
def create_category():
    name = request.form['name']
    description = request.form['description']
    # Lógica para crear categoría
    return redirect(url_for('categories'))

if __name__ == '__main__':
    app.run(debug=True)