from flask import Flask, jsonify, request


app = Flask(__name__, static_folder="static", static_url_path="")

USUARIO_DEMO = {
    "usuario": "alumno",
    "clave": "python123",
    "nombre": "Angel Valadez Torres",
}

MAX_INTENTOS = 3
ESTADO = {"intentos": 0}

CONFIGURACION = {
    "titulo": "Proyecto integrador",
    "subtitulo": "Todas las actividades del semestre en una sola página",
    "mensaje_bienvenida": "Inicia sesión para ejecutar los ejercicios de las tres unidades.",
    "botones": {
        "login": "Ingresar",
        "guardar": "Guardar periférico",
    },
    "enlace": {
        "texto": "Ver los datos que entrega Python",
        "url": "/api/config",
    },
    "imagen": {
        "src": "/images/logo-ingenieria-software.png",
        "alt": "Logo de Ingeniería de Software",
    },
    "menu": [
        {"id": "inicio", "texto": "Inicio"},
        {"id": "unidad1", "texto": "Unidad 1"},
        {"id": "unidad2", "texto": "Unidad 2"},
        {"id": "unidad3", "texto": "Unidad 3"},
        {"id": "cajero", "texto": "Cajero"},
    ],
    "tipos": ["Teclado", "Mouse", "Monitor", "Impresora", "Otro"],
    "alumno": {
        "nombre": "Angel Valadez Torres",
        "grupo": "1B",
        "carrera": "Ingeniería de Software",
        "universidad": "Universidad Autónoma de Zacatecas",
        "profesor": "Dr. Alejandro Morgan Morgan Benita",
    },
    "cajero": [
        {"opcion": "1", "texto": "Consultar saldo"},
        {"opcion": "2", "texto": "Depositar"},
        {"opcion": "3", "texto": "Retirar"},
        {"opcion": "4", "texto": "Salir"},
    ],
}

ACTIVIDADES = [
    {"unidad": "UNIDAD1", "archivo": "01_binario.py", "ruta": "UNIDAD1/01_binario.py", "titulo": "Binario", "prueba": "Prueba con 8, 7, 255 o 0."},
    {"unidad": "UNIDAD1", "archivo": "02_octal.py", "ruta": "UNIDAD1/02_octal.py", "titulo": "Octal", "prueba": "Prueba con 8, 64 o 100."},
    {"unidad": "UNIDAD1", "archivo": "03_hexadecimal.py", "ruta": "UNIDAD1/03_hexadecimal.py", "titulo": "Hexadecimal", "prueba": "Prueba con 10, 255 o 4096."},
    {"unidad": "UNIDAD1", "archivo": "04_binario_compacto.py", "ruta": "UNIDAD1/04_binario_compacto.py", "titulo": "Binario compacto", "prueba": "Debe dar lo mismo que el 01. Prueba con 8."},
    {"unidad": "UNIDAD1", "archivo": "05_octal_compacto.py", "ruta": "UNIDAD1/05_octal_compacto.py", "titulo": "Octal compacto", "prueba": "Debe dar lo mismo que el 02. Prueba con 64."},
    {"unidad": "UNIDAD1", "archivo": "06_hexadecimal_compacto.py", "ruta": "UNIDAD1/06_hexadecimal_compacto.py", "titulo": "Hexadecimal compacto", "prueba": "Debe dar lo mismo que el 03. Prueba con 255."},
    {"unidad": "UNIDAD1", "archivo": "07_primo.py", "ruta": "UNIDAD1/07_primo.py", "titulo": "Número primo", "prueba": "Prueba con 2, 9, 17 o 1."},
    {"unidad": "UNIDAD1", "archivo": "08_primofibonacci.py", "ruta": "UNIDAD1/08_primofibonacci.py", "titulo": "Primo y Fibonacci", "prueba": "Prueba con 13, 7 o 21."},
    {"unidad": "UNIDAD2", "archivo": "01_condiciones.py", "ruta": "UNIDAD2/01_condiciones.py", "titulo": "Condiciones", "prueba": "Al final escribe 0 y luego otro número."},
    {"unidad": "UNIDAD2", "archivo": "02_operadores.py", "ruta": "UNIDAD2/02_operadores.py", "titulo": "Operadores", "prueba": "Prueba + con 4 y 3. Después / con 5 y 0."},
    {"unidad": "UNIDAD2", "archivo": "03_for.py", "ruta": "UNIDAD2/03_for.py", "titulo": "Ciclo for", "prueba": "Escribe 6."},
    {"unidad": "UNIDAD2", "archivo": "04_for1-100.py", "ruta": "UNIDAD2/04_for1-100.py", "titulo": "For del 0 al 100", "prueba": "No pide datos, solo presiona Run."},
    {"unidad": "UNIDAD2", "archivo": "05_for1-100_primo.py", "ruta": "UNIDAD2/05_for1-100_primo.py", "titulo": "Primos del 1 al 100", "prueba": "No pide datos, solo presiona Run."},
    {"unidad": "UNIDAD2", "archivo": "06_reto.py", "ruta": "UNIDAD2/06_reto.py", "titulo": "Reto de la propina", "prueba": "Cuenta 450, propina 10 y 3 personas."},
    {"unidad": "UNIDAD2", "archivo": "07_operadoreslogicos.py", "ruta": "UNIDAD2/07_operadoreslogicos.py", "titulo": "Operadores lógicos", "prueba": "Edad 17, credencial n y adeudo s."},
    {"unidad": "UNIDAD2", "archivo": "08_ifoperadoreslogicos.py", "ruta": "UNIDAD2/08_ifoperadoreslogicos.py", "titulo": "If y operadores lógicos", "prueba": "Edad 18, credencial s y adeudo n."},
    {"unidad": "UNIDAD2", "archivo": "09_break_continue.py", "ruta": "UNIDAD2/09_break_continue.py", "titulo": "Break y continue", "prueba": "Prueba con 9 y con 7."},
    {"unidad": "UNIDAD2", "archivo": "10_while-break.py", "ruta": "UNIDAD2/10_while-break.py", "titulo": "While y break", "prueba": "Escribe d y después a."},
    {"unidad": "UNIDAD2", "archivo": "11_tryexcept.py", "ruta": "UNIDAD2/11_tryexcept.py", "titulo": "Try y except", "prueba": "Escribe abc, luego 150 y luego 18."},
    {"unidad": "UNIDAD2", "archivo": "12_sintry-except.py", "ruta": "UNIDAD2/12_sintry-except.py", "titulo": "Sin try y except", "prueba": "Escribe 150 y luego abc."},
    {"unidad": "UNIDAD2", "archivo": "13_strval.py", "ruta": "UNIDAD2/13_strval.py", "titulo": "Validar texto", "prueba": "Escribe 123 y después   angel    valadez ."},
    {"unidad": "UNIDAD2", "archivo": "14_login.py", "ruta": "UNIDAD2/14_login.py", "titulo": "Login sencillo", "prueba": "Usuario alumno y contraseña python123."},
    {"unidad": "UNIDAD2", "archivo": "15_login.py", "ruta": "UNIDAD2/15_login.py", "titulo": "Login con 3 intentos", "prueba": "Falla tres veces."},
    {"unidad": "UNIDAD2", "archivo": "16_cajero.py", "ruta": "UNIDAD2/16_cajero.py", "titulo": "Cajero automático", "prueba": "Opción 2 con 500, luego 3 con 200, luego 1 y al final 4."},
    {"unidad": "UNIDAD2", "archivo": "17_RetoCajero.py", "ruta": "UNIDAD2/17_RetoCajero.py", "titulo": "Reto del cajero", "prueba": "Entra con alumno / python123."},
    {"unidad": "UNIDAD3", "archivo": "holamundoGUI.py", "ruta": "UNIDAD3/08_10_26/holamundoGUI.py", "titulo": "Hola Mundo con Flask", "prueba": ""},
]

REGISTROS = [
    {"id": 1, "nombre": "Teclado principal", "tipo": "Teclado", "cantidad": 1}
]

CUENTA = {"saldo": 1000.0}
MOVIMIENTOS = []


def buscar_actividad(unidad, archivo):
    for actividad in ACTIVIDADES:
        if actividad["unidad"] == unidad and actividad["archivo"] == archivo:
            return actividad
    return None


def leer_codigo(actividad):
    archivo = open(app.root_path + "/" + actividad["ruta"], encoding="utf-8")
    codigo = archivo.read()
    archivo.close()
    return codigo


def correr(codigo, entradas):
    salida = []
    contador = {"i": 0}

    def mi_print(*cosas):
        textos = []
        for cosa in cosas:
            textos.append(str(cosa))
        salida.append(" ".join(textos) + "\n")

    def mi_input(mensaje=""):
        salida.append(str(mensaje))
        if contador["i"] >= len(entradas):
            raise EOFError
        dato = entradas[contador["i"]]
        contador["i"] += 1
        salida.append(dato + "\n")
        return dato

    esperando = False
    ok = True
    try:
        exec(codigo, {"input": mi_input, "print": mi_print})
    except EOFError:
        esperando = True
    except Exception as error:
        ok = False
        salida.append(type(error).__name__ + ": " + str(error) + "\n")

    return "".join(salida), esperando, ok


def validar_monto(texto):
    try:
        monto = float(str(texto).strip())
    except ValueError:
        return None, "Escribe un número válido."
    if monto > 0 and monto <= 10000:
        return round(monto, 2), ""
    return None, "El monto debe ser mayor a 0 y máximo $10,000."


def movimientos_recientes():
    recientes = []
    for i in range(len(MOVIMIENTOS) - 1, -1, -1):
        recientes.append(MOVIMIENTOS[i])
    return recientes[:8]


def procesar_cajero(opcion, texto):
    saldo = CUENTA["saldo"]

    if opcion == "1":
        return True, f"Saldo: ${saldo:.2f}"
    elif opcion == "2" or opcion == "3":
        monto, error = validar_monto(texto)
        if monto is None:
            return False, error
        if opcion == "2":
            saldo = round(saldo + monto, 2)
            tipo = "Depósito"
            mensaje = f"Depósito realizado: ${monto:.2f}. Saldo: ${saldo:.2f}"
        else:
            if monto > saldo:
                return False, "Fondos insuficientes."
            saldo = round(saldo - monto, 2)
            tipo = "Retiro"
            mensaje = f"Retiro realizado: ${monto:.2f}. Saldo: ${saldo:.2f}"
        CUENTA["saldo"] = saldo
        MOVIMIENTOS.append({"tipo": tipo, "monto": monto, "saldo": saldo})
        return True, mensaje
    elif opcion == "4":
        return True, "Saliendo del cajero automático ..."
    else:
        return False, "Opción inválida"


@app.get("/")
def inicio():
    return app.send_static_file("index.html")


@app.get("/hola")
def hola_mundo():
    return "<h1 style=\"color: blue; font-size: 40px;\">¡Hola Mundo desde Flask!</h1>"


@app.get("/api/config")
def obtener_configuracion():
    return jsonify(CONFIGURACION)


@app.post("/api/login")
def iniciar_sesion():
    datos = request.get_json(silent=True) or {}
    usuario = str(datos.get("usuario", "")).strip().lower()
    clave = str(datos.get("clave", ""))

    if ESTADO["intentos"] >= MAX_INTENTOS:
        return jsonify(ok=False, bloqueado=True,
                       mensaje="Acceso bloqueado. Detén la aplicación y vuelve a ejecutarla."), 403

    if not usuario or not clave:
        return jsonify(ok=False, mensaje="Completa usuario y contraseña."), 400

    if usuario == USUARIO_DEMO["usuario"] and clave == USUARIO_DEMO["clave"]:
        ESTADO["intentos"] = 0
        return jsonify(ok=True, mensaje="Acceso correcto.",
                       usuario={"nombre": USUARIO_DEMO["nombre"]},
                       menu=CONFIGURACION["menu"])

    ESTADO["intentos"] += 1
    restantes = MAX_INTENTOS - ESTADO["intentos"]
    if restantes == 0:
        return jsonify(ok=False, bloqueado=True,
                       mensaje="Credenciales incorrectas. Acceso bloqueado."), 401
    if restantes == 1:
        mensaje = "Credenciales incorrectas. Te queda 1 intento."
    else:
        mensaje = f"Credenciales incorrectas. Te quedan {restantes} intentos."
    return jsonify(ok=False, bloqueado=False, mensaje=mensaje), 401


@app.get("/api/actividades")
def listar_actividades():
    return jsonify(ACTIVIDADES)


@app.get("/api/codigo/<unidad>/<archivo>")
def ver_codigo(unidad, archivo):
    actividad = buscar_actividad(unidad, archivo)
    if actividad is None:
        return jsonify(mensaje="Esa actividad no existe."), 404
    return jsonify(codigo=leer_codigo(actividad))


@app.post("/api/ejecutar")
def ejecutar():
    datos = request.get_json(silent=True) or {}
    actividad = buscar_actividad(str(datos.get("unidad", "")), str(datos.get("archivo", "")))
    entradas = datos.get("entradas", [])

    if actividad is None or actividad["unidad"] == "UNIDAD3":
        return jsonify(ok=False, esperando=False, salida="Esa actividad no se puede ejecutar."), 404

    if type(entradas) != list:
        entradas = []
    texto_entradas = []
    for dato in entradas[:50]:
        texto_entradas.append(str(dato))

    salida, esperando, ok = correr(leer_codigo(actividad), texto_entradas)
    return jsonify(ok=ok, esperando=esperando, salida=salida)


@app.get("/api/perifericos")
def listar_perifericos():
    piezas = 0
    for registro in REGISTROS:
        piezas += registro["cantidad"]
    return jsonify(registros=REGISTROS, total=len(REGISTROS), piezas=piezas)


@app.post("/api/perifericos")
def registrar_periferico():
    datos = request.get_json(silent=True) or {}
    nombre = " ".join(str(datos.get("nombre", "")).split())
    tipo = str(datos.get("tipo", "")).strip()

    try:
        cantidad = int(datos.get("cantidad", 0))
    except (TypeError, ValueError):
        cantidad = 0

    errores = {}
    if len(nombre) < 3:
        errores["nombre"] = "Escribe al menos 3 caracteres."
    if tipo not in CONFIGURACION["tipos"]:
        errores["tipo"] = "Selecciona un tipo válido."
    if cantidad < 1 or cantidad > 50:
        errores["cantidad"] = "La cantidad debe estar entre 1 y 50."

    if errores:
        return jsonify(ok=False, errores=errores, mensaje="Revisa los datos del formulario."), 400

    registro = {"id": len(REGISTROS) + 1, "nombre": nombre, "tipo": tipo, "cantidad": cantidad}
    REGISTROS.append(registro)
    return jsonify(ok=True, mensaje="Periférico guardado.", registro=registro), 201


@app.get("/api/cajero")
def datos_cajero():
    return jsonify(menu=CONFIGURACION["cajero"], saldo=CUENTA["saldo"],
                   movimientos=movimientos_recientes())


@app.post("/api/cajero")
def usar_cajero():
    datos = request.get_json(silent=True) or {}
    opcion = str(datos.get("opcion", "")).strip()
    ok, mensaje = procesar_cajero(opcion, datos.get("monto", ""))
    codigo = 200 if ok else 400
    return jsonify(ok=ok, mensaje=mensaje, salir=(opcion == "4" and ok),
                   saldo=CUENTA["saldo"], movimientos=movimientos_recientes()), codigo


if __name__ == "__main__":
    app.run(debug=True)
