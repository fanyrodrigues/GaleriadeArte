from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Imagem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome_arte = db.Column(db.String(200), nullable=False)
    filename = db.Column(db.String(250), nullable=False)
    
    def __init__(self, nome_arte, filename):
        self.nome_arte = nome_arte
        self.filename = filename