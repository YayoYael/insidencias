from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'cambia-esta-clave-por-una-segura'
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'incidencias.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Incidencia(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(200), nullable=False)
    descripcion = db.Column(db.Text, nullable=True)
    estado = db.Column(db.String(50), default='Abierta')  # Abierta, En progreso, Cerrada
    creado_en = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<Incidencia {self.id} - {self.titulo}>"

# Creamos la base de datos en el contexto de la app al arrancar.
def crear_bd_si_no_existe():
    with app.app_context():
        db.create_all()

@app.route('/')
def index():
    incidencias = Incidencia.query.order_by(Incidencia.creado_en.desc()).all()
    return render_template('index.html', incidencias=incidencias)

@app.route('/incidencia/nueva', methods=['GET', 'POST'])
def nueva_incidencia():
    if request.method == 'POST':
        titulo = request.form.get('titulo', '').strip()
        descripcion = request.form.get('descripcion', '').strip()
        if not titulo:
            flash('El título es obligatorio.', 'danger')
            return redirect(url_for('nueva_incidencia'))
        inc = Incidencia(titulo=titulo, descripcion=descripcion)
        db.session.add(inc)
        db.session.commit()
        flash('Incidencia creada.', 'success')
        return redirect(url_for('index'))
    return render_template('new.html')

@app.route('/incidencia/<int:inc_id>')
def ver_incidencia(inc_id):
    inc = Incidencia.query.get_or_404(inc_id)
    return render_template('detail.html', inc=inc)

@app.route('/incidencia/<int:inc_id>/editar', methods=['GET', 'POST'])
def editar_incidencia(inc_id):
    inc = Incidencia.query.get_or_404(inc_id)
    if request.method == 'POST':
        titulo = request.form.get('titulo', '').strip()
        descripcion = request.form.get('descripcion', '').strip()
        estado = request.form.get('estado', inc.estado)
        if not titulo:
            flash('El título es obligatorio.', 'danger')
            return redirect(url_for('editar_incidencia', inc_id=inc.id))
        inc.titulo = titulo
        inc.descripcion = descripcion
        inc.estado = estado
        db.session.commit()
        flash('Incidencia actualizada.', 'success')
        return redirect(url_for('ver_incidencia', inc_id=inc.id))
    return render_template('edit.html', inc=inc)

@app.route('/incidencia/<int:inc_id>/eliminar', methods=['POST'])
def eliminar_incidencia(inc_id):
    inc = Incidencia.query.get_or_404(inc_id)
    db.session.delete(inc)
    db.session.commit()
    flash('Incidencia eliminada.', 'info')
    return redirect(url_for('index'))

if __name__ == '__main__':
    # Aseguramos que la BD existe antes de arrancar la app
    crear_bd_si_no_existe()
    app.run(debug=True)