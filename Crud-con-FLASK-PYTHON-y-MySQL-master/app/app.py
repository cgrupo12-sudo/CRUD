from flask import Flask, render_template, request, redirect, url_for, jsonify, session
from controller.controllerCarro import *
from controller.controller_usuarios import registrar_usuario
from controller.controller_usuarios import registrar_usuario, validar_credenciales, obtener_todos_usuarios
from controller.controller_usuarios import (
    registrar_usuario,
    validar_credenciales,
    obtener_todos_usuarios,
    obtener_usuario_por_id,
    actualizar_usuario,
    toggle_usuario_activo
)
import os
from werkzeug.utils import secure_filename
import string
import random

app = Flask(__name__)
app.secret_key = 'tu_clave_secreta_aqui'  # ¡Cambia esto en producción!
application = app

# === DECORADOR PARA PROTEGER RUTAS ===
def login_required(f):
    from functools import wraps
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'logueado' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# === RUTA DE LOGIN ===
from controller.controller_usuarios import validar_credenciales

@app.route('/login', methods=['GET', 'POST'])
def login():
    msg = ''
    if request.method == 'POST':
        usuario = request.form['usuario']
        password = request.form['password']
        
        user = validar_credenciales(usuario, password)
        if user:
            session['logueado'] = True
            session['usuario'] = user['usuario']
            session['id_usuario'] = user['id']  # opcional, útil después
            return redirect(url_for('inicio'))
        else:
            msg = 'Usuario o contraseña incorrectos'
    return render_template('public/login.html', msg=msg)

# === RUTA PRINCIPAL PROTEGIDA ===
@app.route('/', methods=['GET','POST'])
@login_required
def inicio():
    return render_template('public/layout.html', miData=listaCarros())


@app.route('/usuarios')
@login_required
def lista_usuarios():
    usuarios = obtener_todos_usuarios()
    return render_template('public/usuarios.html', usuarios=usuarios)


# === Ver formulario de edición de usuario ===
@app.route('/usuario/editar/<int:id>', methods=['GET'])
@login_required
def form_editar_usuario(id):
    usuario = obtener_usuario_por_id(id)
    if not usuario:
        return render_template('public/usuarios.html', usuarios=obtener_todos_usuarios(), msg="Usuario no encontrado", tipo="error")
    return render_template('public/editar_usuario.html', usuario=usuario)


# === Procesar actualización de usuario ===
@app.route('/usuario/actualizar/<int:id>', methods=['POST'])
@login_required
def actualizar_usuario_route(id):
    nombre_completo = request.form['nombre_completo']
    usuario = request.form['usuario']
    email = request.form.get('email') or None

    resultado = actualizar_usuario(id, nombre_completo, usuario, email)
    msg = resultado['mensaje']
    exito = resultado['exito']

    # Volver a cargar la lista con mensaje
    return render_template('public/usuarios.html', usuarios=obtener_todos_usuarios(), msg=msg, exito=exito)


# === Activar/Desactivar usuario (vía POST) ===
@app.route('/usuario/toggle-activo/<int:id>', methods=['POST'])
@login_required
def toggle_activo_route(id):
    toggle_usuario_activo(id)
    return redirect(url_for('lista_usuarios'))

# === RUTA DE REGISTRO ===
from controller.controller_usuarios import registrar_usuario

@app.route('/registro', methods=['GET', 'POST'])
def registro():
    if request.method == 'POST':
        nombre_completo = request.form['nombre_completo']
        usuario = request.form['usuario']
        password = request.form['password']
        email = request.form.get('email') or None  # Opcional

        resultado = registrar_usuario(nombre_completo, usuario, password, email)
        if resultado['exito']:
            return render_template('public/registro.html', msg=resultado['mensaje'], exito=True)
        else:
            return render_template('public/registro.html', msg=resultado['mensaje'], exito=False)
    
    return render_template('public/registro.html')

# === TODAS LAS DEMÁS RUTAS TAMBIÉN DEBEN ESTAR PROTEGIDAS ===
@app.route('/registrar-carro', methods=['GET','POST'])
@login_required
def addCarro():
    return render_template('public/acciones/add.html')

@app.route('/carro', methods=['POST'])
@login_required
def formAddCarro():
    # ... (tu código existente)
    if request.method == 'POST':
        marca = request.form['marca']
        modelo = request.form['modelo']
        year = request.form['year']
        color = request.form['color']
        puertas = request.form['puertas']
        favorito = request.form['favorito']
        
        if(request.files['foto'] !=''):
            file = request.files['foto']
            nuevoNombreFile = recibeFoto(file)
            resultData = registrarCarro(marca, modelo, year, color, puertas, favorito, nuevoNombreFile)
            if(resultData ==1):
                return render_template('public/layout.html', miData=listaCarros(), msg='El Registro fue un éxito', tipo=1)
            else:
                return render_template('public/layout.html', msg='Error al registrar', tipo=1)   
        else:
            return render_template('public/layout.html', msg='Debe cargar una foto', tipo=1)

@app.route('/form-update-carro/<string:id>', methods=['GET','POST'])
@login_required
def formViewUpdate(id):
    # ... (tu código existente)
    if request.method == 'GET':
        resultData = updateCarro(id)
        if resultData:
            return render_template('public/acciones/update.html', dataInfo=resultData)
        else:
            return render_template('public/layout.html', miData=listaCarros(), msg='No existe el carro', tipo=1)
    else:
        return render_template('public/layout.html', miData=listaCarros(), msg='Método HTTP incorrecto', tipo=1)

@app.route('/ver-detalles-del-carro/<int:idCarro>', methods=['GET', 'POST'])
@login_required
def viewDetalleCarro(idCarro):
    if request.method == 'GET':
        resultData = detallesdelCarro(idCarro)
        if resultData:
            return render_template('public/acciones/view.html', infoCarro=resultData, msg='Detalles del Carro', tipo=1)
        else:
            return render_template('public/layout.html', msg='No existe el Carro', tipo=1)
    return redirect(url_for('inicio'))

@app.route('/actualizar-carro/<string:idCarro>', methods=['POST'])
@login_required
def formActualizarCarro(idCarro):
    # ... (tu código existente)
    if request.method == 'POST':
        marca = request.form['marca']
        modelo = request.form['modelo']
        year = request.form['year']
        color = request.form['color']
        puertas = request.form['puertas']
        favorito = request.form['favorito']
        
        foto_carro = None
        if 'foto' in request.files and request.files['foto'].filename != '':
            file = request.files['foto']
            foto_carro = recibeFoto(file)

        resultData = recibeActualizarCarro(marca, modelo, year, color, puertas, favorito, foto_carro, idCarro)
        
        if resultData == 1:
            return render_template('public/layout.html', miData=listaCarros(), msg='Datos del carro actualizados', tipo=1)
        else:
            return render_template('public/layout.html', miData=listaCarros(), msg='No se pudo actualizar', tipo=1)

@app.route('/borrar-carro', methods=['GET', 'POST'])
@login_required
def formViewBorrarCarro():
    if request.method == 'POST':
        idCarro = request.form['id']
        nombreFoto = request.form['nombreFoto']
        resultData = eliminarCarro(idCarro, nombreFoto)
        return jsonify([1]) if resultData == 1 else jsonify([0])

# === FUNCIONES AUXILIARES (sin cambios) ===
def eliminarCarro(idCarro='', nombreFoto=''):
    conexion_MySQLdb = connectionBD()
    cur = conexion_MySQLdb.cursor(dictionary=True)
    cur.execute('DELETE FROM carros WHERE id=%s', (idCarro,))
    conexion_MySQLdb.commit()
    resultado_eliminar = cur.rowcount
    
    basepath = os.path.dirname(__file__)
    url_File = os.path.join(basepath, 'static/assets/fotos_carros', nombreFoto)
    if os.path.exists(url_File):
        os.remove(url_File)
    
    conexion_MySQLdb.close()
    return resultado_eliminar

def recibeFoto(file):
    basepath = os.path.dirname(__file__)
    filename = secure_filename(file.filename)
    extension = os.path.splitext(filename)[1]
    nuevoNombreFile = ''.join(random.choices(string.ascii_letters + string.digits, k=10)) + extension
    upload_path = os.path.join(basepath, 'static/assets/fotos_carros', nuevoNombreFile)
    file.save(upload_path)
    return nuevoNombreFile

# === MANEJO DE ERROR 404 ===
@app.errorhandler(404)
def not_found(error):
    return redirect(url_for('login'))

# === CERRAR SESIÓN (OPCIONAL PERO RECOMENDADO) ===
@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

if __name__ == "__main__":
    app.run(debug=True, port=8000)