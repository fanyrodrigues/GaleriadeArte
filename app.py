# Importando o Flask
from flask import Flask, render_template
# Importando o PyMySQL
import pymysql
# Importando as rotas que estão nos controllers
from controllers import routes
# Importando os models
from models.database import db

# Carregando o Flask na variável app
app = Flask(__name__, template_folder='views')

# Define o nome do banco de dados
DB_NAME = 'galeria_arte'

# CORREÇÃO: Configuração correta do SQLAlchemy
app.config['SQLALCHEMY_DATABASE_URI'] = f'mysql+pymysql://root:@localhost/{DB_NAME}'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Defiindo o segredo da sessão
app.config['SECRET_KEY'] = 'galeriaArteSecret'

# Passando o flask para SQLAlchemy ANTES de chamar as rotas
db.init_app(app)

# Chamando as rotas
routes.init_app(app)

# Iniciando o servidor no localhost, porta 5000, modo de depuração ativado
if __name__ == '__main__':
    # Criando os dados de conexão:
    connection = pymysql.connect(host='localhost',
                                 user='root',
                                 password='',
                                 charset='utf8mb4',
                                 cursorclass=pymysql.cursors.DictCursor)
    # Tentando criar o banco
    # Try, trata o sucesso
    try:
        # with cria um recurso temporariamente
        with connection.cursor() as cursor:  # alias
            # Cria o banco de dados (se ele não existir)
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_NAME}")
            print(f"O banco de dados {DB_NAME} está criado!")
    # Except, trata a falha
    except Exception as e:
        print(f"Erro ao criar o banco de dados: {e}")
    finally:
        connection.close()

    # Criando as tabelas a partir do model
    with app.app_context():
        db.create_all()
        print("Tabelas criadas com sucesso!")
        
    app.config['UPLOAD_FOLDER'] = 'static/uploads/'
    app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16 MB

    # Inicializando a aplicação Flask
    app.run(host='localhost', port=5000, debug=True)