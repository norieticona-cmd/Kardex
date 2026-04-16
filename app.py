from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

# Inicializar la base de datos
def init_database():
    conn = sqlite3.connect('kardex.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS personas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            telefono TEXT NOT NULL,
            fecha_nac DATE NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

# Conexión limpia
def get_db_connection():
    conn = sqlite3.connect('kardex.db')
    conn.row_factory = sqlite3.Row  # permite acceder por nombre de columna
    return conn

init_database()

@app.route('/')
def index():
    conn = get_db_connection()
    personas = conn.execute('SELECT * FROM personas').fetchall()
    conn.close()
    return render_template('index.html', personas=personas)

@app.route('/create')
def create():
    return render_template('create.html')

@app.route('/save', methods=['POST'])
def save():
    nombre = request.form['nombre']
    telefono = request.form['telefono']
    fecha_nac = request.form['fecha_nac']

    conn = get_db_connection()
    conn.execute('INSERT INTO personas (nombre, telefono, fecha_nac) VALUES (?, ?, ?)',
                 (nombre, telefono, fecha_nac))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

@app.route('/edit/<int:id>')
def edit(id):
    conn = get_db_connection()
    persona = conn.execute('SELECT * FROM personas WHERE id = ?', (id,)).fetchone()
    conn.close()
    if persona is None:
        return "Registro no encontrado", 404
    return render_template('edit.html', persona=persona)

@app.route('/update', methods=['POST'])
def update():
    id = request.form['id']
    nombre = request.form['nombre']
    telefono = request.form['telefono']
    fecha_nac = request.form['fecha_nac']

    conn = get_db_connection()
    conn.execute('UPDATE personas SET nombre = ?, telefono = ?, fecha_nac = ? WHERE id = ?',
                 (nombre, telefono, fecha_nac, id))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

@app.route('/delete/<int:id>')
def delete(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM personas WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
