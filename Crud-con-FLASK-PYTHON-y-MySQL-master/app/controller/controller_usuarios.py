# app/controller/controller_usuarios.py

from conexionBD import connectionBD
from werkzeug.security import generate_password_hash, check_password_hash

def obtener_usuario_por_usuario(usuario):
    """Obtiene un usuario por su nombre de usuario."""
    try:
        with connectionBD() as conexion_MySQLdb:
            with conexion_MySQLdb.cursor(dictionary=True) as cursor:
                cursor.execute("SELECT * FROM usuarios WHERE usuario = %s", (usuario,))
                return cursor.fetchone()
    except Exception as e:
        print(f"Error al obtener usuario: {e}")
        return None


def registrar_usuario(nombre_completo, usuario, password, email=None):
    """Registra un nuevo usuario con contraseña hasheada."""
    try:
        # Verificar si el usuario ya existe
        if obtener_usuario_por_usuario(usuario):
            return {"exito": False, "mensaje": "El nombre de usuario ya está en uso."}

        hashed_pw = generate_password_hash(password)

        with connectionBD() as conexion_MySQLdb:
            with conexion_MySQLdb.cursor() as cursor:
                sql = """
                    INSERT INTO usuarios (nombre_completo, usuario, password, email)
                    VALUES (%s, %s, %s, %s)
                """
                cursor.execute(sql, (nombre_completo, usuario, hashed_pw, email))
                conexion_MySQLdb.commit()
                return {"exito": True, "mensaje": "Usuario registrado con éxito."}
    except Exception as e:
        print(f"Error al registrar usuario: {e}")
        return {"exito": False, "mensaje": "Error al registrar el usuario."}


def validar_credenciales(usuario, password):
    """Valida credenciales y devuelve el usuario si es correcto."""
    user = obtener_usuario_por_usuario(usuario)
    if user and check_password_hash(user['password'], password):
        return user
    return None

def obtener_todos_usuarios():
    """Obtiene todos los usuarios de la base de datos."""
    try:
        with connectionBD() as conexion_MySQLdb:
            with conexion_MySQLdb.cursor(dictionary=True) as cursor:
                cursor.execute("SELECT id, nombre_completo, usuario, email, fecha_registro, activo FROM usuarios ORDER BY fecha_registro DESC")
                return cursor.fetchall()
    except Exception as e:
        print(f"Error al obtener usuarios: {e}")
        return []
    
def obtener_usuario_por_id(id_usuario):
    """Obtiene un usuario por su ID."""
    try:
        with connectionBD() as conexion_MySQLdb:
            with conexion_MySQLdb.cursor(dictionary=True) as cursor:
                cursor.execute("SELECT * FROM usuarios WHERE id = %s", (id_usuario,))
                return cursor.fetchone()
    except Exception as e:
        print(f"Error al obtener usuario por ID: {e}")
        return None


def actualizar_usuario(id_usuario, nombre_completo, usuario, email=None):
    """Actualiza los datos de un usuario (sin cambiar contraseña)."""
    try:
        # Verificar si el nombre de usuario ya existe en otro registro
        with connectionBD() as conexion_MySQLdb:
            with conexion_MySQLdb.cursor(dictionary=True) as cursor:
                cursor.execute("SELECT id FROM usuarios WHERE usuario = %s AND id != %s", (usuario, id_usuario))
                if cursor.fetchone():
                    return {"exito": False, "mensaje": "El nombre de usuario ya está en uso."}

                sql = """
                    UPDATE usuarios 
                    SET nombre_completo = %s, usuario = %s, email = %s 
                    WHERE id = %s
                """
                cursor.execute(sql, (nombre_completo, usuario, email, id_usuario))
                conexion_MySQLdb.commit()
                return {"exito": True, "mensaje": "Usuario actualizado con éxito."}
    except Exception as e:
        print(f"Error al actualizar usuario: {e}")
        return {"exito": False, "mensaje": "Error al actualizar el usuario."}


def toggle_usuario_activo(id_usuario):
    """Cambia el estado 'activo' de un usuario (1 ↔ 0)."""
    try:
        with connectionBD() as conexion_MySQLdb:
            with conexion_MySQLdb.cursor(dictionary=True) as cursor:
                # Obtener estado actual
                cursor.execute("SELECT activo FROM usuarios WHERE id = %s", (id_usuario,))
                user = cursor.fetchone()
                if not user:
                    return False
                nuevo_estado = 0 if user['activo'] else 1
                cursor.execute("UPDATE usuarios SET activo = %s WHERE id = %s", (nuevo_estado, id_usuario))
                conexion_MySQLdb.commit()
                return True
    except Exception as e:
        print(f"Error al cambiar estado de usuario: {e}")
        return False