
import os

from flask import (
    Flask, render_template, request,
    redirect, url_for, session
)
from dotenv import load_dotenv

from database.usuarios import (
    registrar_usuario,
    verificar_usuario,
    contar_usuarios,
    contar_clientes_activos,
    listar_clientes,
    cambiar_estado_cliente
)

from database.animales import (
    registrar_animal,
    listar_animales,
    cambiar_estado_animal,
    listar_historial_animales
)

# Cargar variables de entorno
load_dotenv()

app = Flask(__name__)

# Configuración de seguridad
app.secret_key = os.getenv("FLASK_SECRET_KEY")

if not app.secret_key:
    raise RuntimeError("No se encontró FLASK_SECRET_KEY en el archivo .env")

app.config.update(
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
    PERMANENT_SESSION_LIFETIME=28800
)

# Pantalla principal
@app.route("/")
def inicio():
    return render_template("login/login.html")

# Registro de usuarios
@app.route("/registro", methods=["POST"])
def registro():

    nombre = request.form.get("nombre", "").strip()
    cedula = request.form.get("cedula", "").strip()
    correo = request.form.get("correo", "").strip().lower()
    telefono = request.form.get("telefono", "").strip()
    password = request.form.get("password", "")
    confirmar_password = request.form.get("confirmar_password", "")
    acepta_terminos = request.form.get("aceptar_terminos")

    if not all([nombre, cedula, correo, password, confirmar_password]):
        mensaje = "Completa todos los campos obligatorios."
        tipo = "error"

    elif acepta_terminos != "si":
        mensaje = "Debes aceptar los términos y condiciones."
        tipo = "error"

    elif len(password) < 8:
        mensaje = "La contraseña debe tener al menos 8 caracteres."
        tipo = "error"

    elif password != confirmar_password:
        mensaje = "Las contraseñas no coinciden."
        tipo = "error"

    else:
        correcto, mensaje = registrar_usuario(
            nombre, cedula, correo, telefono, password
        )
        tipo = "exito" if correcto else "error"

    return render_template(
        "login/login.html",
        mensaje=mensaje,
        tipo_mensaje=tipo
    )

# Inicio de sesión
@app.route("/login", methods=["POST"])
def login():

    correo = request.form.get("correo", "").strip().lower()
    password = request.form.get("password", "")

    if not correo or not password:
        return render_template(
            "login/login.html",
            mensaje="Ingresa tu correo y contraseña.",
            tipo_mensaje="error"
        )

    usuario = verificar_usuario(correo, password)

    if usuario is None:
        return render_template(
            "login/login.html",
            mensaje="Correo o contraseña incorrectos.",
            tipo_mensaje="error"
        )

    if usuario["estado"] != "activo":
        return render_template(
            "login/login.html",
            mensaje="Tu cuenta está suspendida. Contacta al administrador.",
            tipo_mensaje="error"
        )

       # Crear sesión del usuario
    session.clear()
    session.permanent = True
    session["usuario_id"] = usuario["id"]
    session["nombre"] = usuario["nombre_completo"]
    session["rol"] = usuario["rol"]

    # Redirigir según el rol
    if usuario["rol"] == "administrador":
        return redirect(url_for("panel_administrador"))

    return redirect(url_for("panel_cliente"))

# ========================================
# PANEL DEL CLIENTE
# ========================================

@app.route("/cliente/dashboard")
def panel_cliente():

    if "usuario_id" not in session:
        return redirect(url_for("inicio"))

    if session.get("rol") != "cliente":
        return redirect(url_for("inicio"))

    return render_template("cliente/dashboard.html")

# ========================================
# PANEL DEL ADMINISTRADOR
# ========================================

@app.route("/administrador/dashboard")
def panel_administrador():
    if "usuario_id" not in session:
        return redirect(url_for("inicio"))

    if session.get("rol") != "administrador":
        return redirect(url_for("inicio"))

    total_usuarios = contar_usuarios()
    clientes_activos = contar_clientes_activos()
    clientes = listar_clientes()

    return render_template(
        "administrador/dashboard.html",
        total_usuarios=total_usuarios,
        clientes_activos=clientes_activos,
        clientes=clientes
    )    
    # ACTIVAR O SUSPENDER CLIENTES
@app.route("/administrador/cliente/<int:usuario_id>/estado", methods=["POST"])
def actualizar_estado_cliente(usuario_id):

    if "usuario_id" not in session:
        return redirect(url_for("inicio"))

    if session.get("rol") != "administrador":
        return redirect(url_for("inicio"))

    nuevo_estado = request.form.get("estado")

    if nuevo_estado not in ("activo", "suspendido"):
        return redirect(url_for("panel_administrador"))

    cambiar_estado_cliente(usuario_id, nuevo_estado)

    return redirect(url_for("panel_administrador"))

# ========================================
# MÓDULO DE GANADO
# ========================================

@app.route("/cliente/ganado")
def panel_ganado():

    if "usuario_id" not in session:
        return redirect(url_for("inicio"))

    if session.get("rol") != "cliente":
        return redirect(url_for("inicio"))

    animales = listar_animales(session["usuario_id"])

    return render_template(
        "cliente/ganado.html",
        animales=animales
    )  
# HISTORIAL DE ANIMALES
@app.route("/cliente/ganado/historial")
def historial_ganado():

    if "usuario_id" not in session:
        return redirect(url_for("inicio"))

    if session.get("rol") != "cliente":
        return redirect(url_for("inicio"))

    historial = listar_historial_animales(session["usuario_id"])

    return render_template(
        "cliente/historial_ganado.html",
        historial=historial
    )
   
# REGISTRAR NUEVO ANIMAL

@app.route("/cliente/ganado/registrar", methods=["GET", "POST"])
def nuevo_animal():

    if "usuario_id" not in session:
        return redirect(url_for("inicio"))

    if session.get("rol") != "cliente":
        return redirect(url_for("inicio"))

    if request.method == "POST":

        nombre = request.form.get("nombre", "").strip()
        raza = request.form.get("raza", "").strip()
        sexo = request.form.get("sexo", "")
        fecha_nacimiento = request.form.get("fecha_nacimiento") or None
        color = request.form.get("color", "").strip()
        peso = request.form.get("peso") or None
        observaciones = request.form.get("observaciones", "").strip()

        if sexo not in ("Macho", "Hembra"):
            return render_template(
                "cliente/registrar_animal.html",
                mensaje="Debes seleccionar el sexo del animal."
            )

        try:
            peso = float(peso) if peso else None

            if peso is not None and peso <= 0:
                raise ValueError

        except ValueError:
            return render_template(
                "cliente/registrar_animal.html",
                mensaje="El peso debe ser un número mayor que cero."
            )

        correcto, mensaje = registrar_animal(
            session["usuario_id"],
            nombre,
            raza,
            sexo,
            fecha_nacimiento,
            color,
            peso,
            observaciones
        )

        if correcto:
            return redirect(url_for("panel_ganado"))

        return render_template(
            "cliente/registrar_animal.html",
            mensaje=mensaje
        )

    return render_template("cliente/registrar_animal.html")



# CAMBIAR ESTADO DE UN ANIMAL
@app.route("/cliente/ganado/<int:animal_id>/estado", methods=["POST"])
def actualizar_estado_animal(animal_id):

    if "usuario_id" not in session:
        return redirect(url_for("inicio"))

    if session.get("rol") != "cliente":
        return redirect(url_for("inicio"))

    nuevo_estado = request.form.get("estado")

    if nuevo_estado == "Vendido":
        fecha_evento = request.form.get("fecha_evento") or None

    elif nuevo_estado == "Fallecido":
        fecha_evento = request.form.get("fecha_evento_fallecimiento") or None

    else:
        return redirect(url_for("panel_ganado"))

    valor_venta = request.form.get("valor_venta") or None

    motivo_fallecimiento = request.form.get(
        "motivo_fallecimiento", ""
    ).strip()

    if nuevo_estado == "Vendido":

        if not fecha_evento:
            return redirect(url_for("panel_ganado"))

        try:
            valor_venta = float(valor_venta) if valor_venta else None

            if valor_venta is not None and valor_venta <= 0:
                return redirect(url_for("panel_ganado"))

        except ValueError:
            return redirect(url_for("panel_ganado"))

    if nuevo_estado == "Fallecido" and not fecha_evento:
        return redirect(url_for("panel_ganado"))

    correcto, mensaje = cambiar_estado_animal(
        session["usuario_id"],
        animal_id,
        nuevo_estado,
        fecha_evento,
        valor_venta,
        motivo_fallecimiento
    )

    if not correcto:
        print(mensaje)

    return redirect(url_for("panel_ganado"))



# Cerrar sesión
@app.route("/cerrar-sesion")
def cerrar_sesion():

    session.clear()
    return redirect(url_for("inicio"))

if __name__ == "__main__":
    app.run(debug=True)
    
    