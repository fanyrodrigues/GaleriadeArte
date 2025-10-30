# Importando o Flask
from flask import Flask, render_template

import pymysql

from controllers import routes

from models.database import db


app = Flask(__name__, template_folder='views')


DB_NAME = 'galeria_arte'

app.config['SQLALCHEMY_DATABASE_URI'] = f'mysql+pymysql://root:@localhost/{DB_NAME}'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False


app.config['SECRET_KEY'] = 'galeriaArteSecret'

db.init_app(app)


routes.init_app(app)


if __name__ == '__main__':
    
    connection = pymysql.connect(host='localhost',
                                 user='root',
                                 password='',
                                 charset='utf8mb4',
                                 cursorclass=pymysql.cursors.DictCursor)

 
    try:
        
        with connection.cursor() as cursor:  
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_NAME}")
            print(f"O banco de dados {DB_NAME} está criado!")
   
    except Exception as e:
        print(f"Erro ao criar o banco de dados: {e}")
    finally:
        connection.close()

 
    with app.app_context():
        db.create_all()
        print("Tabelas criadas com sucesso!")
        
    app.config['UPLOAD_FOLDER'] = 'static/uploads/'
    app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  

  
    app.run(host='localhost', port=5000, debug=True)