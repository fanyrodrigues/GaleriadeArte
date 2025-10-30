from flask import render_template, request, url_for, redirect, flash
from models.database import db, Imagem
import os
import uuid

def init_app(app):
    app.config['UPLOAD_FOLDER'] = os.path.join('static', 'uploads')
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

    @app.route('/')
    def home():
        return render_template('index.html')

    @app.route('/galeria')
    def galeria():
        imagens = Imagem.query.all()
        return render_template('galeria.html', imagens=imagens)

    @app.route('/cadastrar', methods=['GET', 'POST'])
    def cadastrar():
        if request.method == 'POST':
            nome_arte = request.form['nome_arte']
            file = request.files['imagem']
            
            if not arquivos_permitidos(file.filename):
                flash('Tipo de arquivo não permitido. Use PNG, JPG, JPEG ou GIF.', 'danger')
                return redirect(request.url)
            
         
            filename = str(uuid.uuid4()) + os.path.splitext(file.filename)[1]
            
      
            img = Imagem(nome_arte=nome_arte, filename=filename)
            db.session.add(img)
            db.session.commit()
            
         
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
            
            flash('Arte cadastrada com sucesso!', 'success')
            return redirect(url_for('galeria'))
        
        return render_template('cadastrar.html')

    @app.route('/excluir/<int:id>')
    def excluir(id):
        imagem = Imagem.query.get(id)
        if imagem:
        
            try:
                os.remove(os.path.join(app.config['UPLOAD_FOLDER'], imagem.filename))
            except:
                pass
            
            db.session.delete(imagem)
            db.session.commit()
            flash('Arte excluída com sucesso!', 'success')
        
        return redirect(url_for('galeria'))

    FILE_TYPES = set(['png', 'jpg', 'jpeg', 'gif'])
    def arquivos_permitidos(filename):
        return '.' in filename and filename.rsplit('.', 1)[1].lower() in FILE_TYPES