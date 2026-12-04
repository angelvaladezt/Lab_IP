"use strict";

const $ = (id) => document.getElementById(id);

const PROMPT = "PS C:\\Users\\Angel\\Proyecto_Integrador_Final> ";

const VISTAS = {
  inicio: "vistaInicio",
  unidad1: "vistaEjercicios",
  unidad2: "vistaEjercicios",
  unidad3: "vistaUnidad3",
  cajero: "vistaCajero",
};

let actividades = [];
let actividadActual = null;
let entradas = [];
let probados = [];
let opcionCajero = "";
let alAceptarVentana = null;

function mostrarEstado(elemento, mensaje, tipo = "") {
  elemento.textContent = mensaje;
  elemento.className = "status " + tipo;
}

async function pedirJson(url, opciones = {}) {
  const respuesta = await fetch(url, opciones);
  const datos = await respuesta.json();
  if (!respuesta.ok) {
    const error = new Error(datos.mensaje || "La solicitud no pudo completarse.");
    error.datos = datos;
    throw error;
  }
  return datos;
}

function enviarJson(url, cuerpo) {
  return pedirJson(url, {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify(cuerpo),
  });
}

async function cargarConfiguracion() {
  try {
    const configuracion = await pedirJson("/api/config");
    $("appTitle").textContent = configuracion.titulo;
    $("appSubtitle").textContent = configuracion.subtitulo;
    $("welcomeText").textContent = configuracion.mensaje_bienvenida;
    $("loginButton").textContent = configuracion.botones.login;
    $("saveButton").textContent = configuracion.botones.guardar;
    $("dataLink").textContent = configuracion.enlace.texto;
    $("dataLink").href = configuracion.enlace.url;
    $("homeImage").src = configuracion.imagen.src;
    $("homeImage").alt = configuracion.imagen.alt;
    llenarTipos(configuracion.tipos);
    llenarAlumno(configuracion.alumno);
  } catch (error) {
    mostrarEstado($("loginStatus"), "No fue posible cargar la configuración.", "error");
  }
}

function llenarTipos(tipos) {
  $("deviceType").replaceChildren();
  const primera = document.createElement("option");
  primera.value = "";
  primera.textContent = "Selecciona un tipo";
  $("deviceType").append(primera);
  tipos.forEach((tipo) => {
    const opcion = document.createElement("option");
    opcion.value = tipo;
    opcion.textContent = tipo;
    $("deviceType").append(opcion);
  });
}

function llenarAlumno(alumno) {
  const datos = [
    ["Alumno", alumno.nombre],
    ["Grupo", alumno.grupo],
    ["Carrera", alumno.carrera],
    ["Universidad", alumno.universidad],
    ["Profesor", alumno.profesor],
  ];
  $("alumnoDatos").replaceChildren();
  datos.forEach((par) => {
    const dt = document.createElement("dt");
    const dd = document.createElement("dd");
    dt.textContent = par[0];
    dd.textContent = par[1];
    $("alumnoDatos").append(dt, dd);
  });
}

$("loginForm").addEventListener("submit", async (evento) => {
  evento.preventDefault();
  const credenciales = {
    usuario: $("userInput").value,
    clave: $("passwordInput").value,
  };

  $("loginButton").disabled = true;
  mostrarEstado($("loginStatus"), "Comprobando credenciales…");

  try {
    const datos = await enviarJson("/api/login", credenciales);
    mostrarEstado($("loginStatus"), datos.mensaje, "success");
    $("sessionText").textContent = "Sesión: " + datos.usuario.nombre;
    construirMenu(datos.menu);
    actividades = await pedirJson("/api/actividades");
    $("loginPanel").hidden = true;
    $("applicationPanel").hidden = false;
    abrirVista("inicio");
  } catch (error) {
    mostrarEstado($("loginStatus"), error.message, "error");
    if (error.datos && error.datos.bloqueado) {
      $("userInput").disabled = true;
      $("passwordInput").disabled = true;
      return;
    }
  }
  $("loginButton").disabled = false;
});

$("logoutButton").addEventListener("click", () => {
  abrirVentana("Cerrar sesión", "¿Seguro que quieres cerrar la sesión?", cerrarSesion, true);
});

function cerrarSesion() {
  $("applicationPanel").hidden = true;
  $("loginPanel").hidden = false;
  $("passwordInput").value = "";
  mostrarEstado($("loginStatus"), "");
  reiniciarTerminal();
}

function construirMenu(items) {
  $("mainMenu").replaceChildren();
  items.forEach((item) => {
    const boton = document.createElement("button");
    boton.type = "button";
    boton.textContent = item.texto;
    boton.dataset.vista = item.id;
    $("mainMenu").append(boton);
  });
}

$("mainMenu").addEventListener("click", (evento) => {
  const boton = evento.target.closest("button[data-vista]");
  if (boton) abrirVista(boton.dataset.vista);
});

function abrirVista(id) {
  document.querySelectorAll(".view").forEach((seccion) => {
    seccion.hidden = seccion.id !== VISTAS[id];
  });
  $("mainMenu").querySelectorAll("button").forEach((boton) => {
    if (boton.dataset.vista === id) boton.setAttribute("aria-current", "page");
    else boton.removeAttribute("aria-current");
  });

  if (id === "inicio") actualizarResumen();
  if (id === "unidad1") mostrarLista("UNIDAD1");
  if (id === "unidad2") mostrarLista("UNIDAD2");
  if (id === "unidad3") {
    cargarCodigoHola();
    cargarPerifericos();
  }
  if (id === "cajero") cargarCajero();
}

async function actualizarResumen() {
  const ejecutables = actividades.filter((a) => a.unidad !== "UNIDAD3");
  $("statEjercicios").textContent = ejecutables.length;
  try {
    const datos = await pedirJson("/api/perifericos");
    $("statPerifericos").textContent = datos.total;
  } catch (error) {
    $("statPerifericos").textContent = "-";
  }
}

function mostrarCodigo(contenedor, codigo) {
  contenedor.replaceChildren();
  codigo.split("\n").forEach((texto) => {
    const linea = document.createElement("div");
    linea.className = "line";
    linea.textContent = texto;
    contenedor.append(linea);
  });
}

function mostrarLista(unidad) {
  $("tituloLista").textContent = unidad === "UNIDAD1" ? "Unidad 1" : "Unidad 2";
  $("listaActividades").replaceChildren();

  const lista = actividades.filter((a) => a.unidad === unidad);
  lista.forEach((actividad) => {
    const boton = document.createElement("button");
    boton.type = "button";
    boton.className = "activity";
    boton.dataset.archivo = actividad.archivo;
    if (probados.includes(actividad.archivo + actividad.unidad)) boton.classList.add("tested");

    const titulo = document.createElement("b");
    titulo.textContent = actividad.titulo;
    const archivo = document.createElement("small");
    archivo.textContent = actividad.archivo;
    boton.append(titulo, archivo);

    boton.addEventListener("click", () => seleccionarActividad(actividad, boton));
    $("listaActividades").append(boton);
  });

  seleccionarActividad(lista[0], $("listaActividades").firstElementChild);
}

async function seleccionarActividad(actividad, boton) {
  actividadActual = actividad;
  document.querySelectorAll(".activity").forEach((b) => b.classList.remove("selected"));
  boton.classList.add("selected");

  $("etiquetaUnidad").textContent = actividad.unidad.replace("UNIDAD", "UNIDAD ");
  $("tituloActividad").textContent = actividad.titulo;
  $("archivoActividad").textContent = actividad.unidad + "/" + actividad.archivo;
  $("nombreArchivo").textContent = actividad.archivo;
  $("pruebaActividad").textContent = actividad.prueba;
  $("ejecutar").disabled = false;
  reiniciarTerminal();

  try {
    const datos = await pedirJson("/api/codigo/" + actividad.unidad + "/" + actividad.archivo);
    mostrarCodigo($("codigoActividad"), datos.codigo);
  } catch (error) {
    $("codigoActividad").textContent = "No se pudo mostrar el archivo.";
  }
}

function reiniciarTerminal() {
  entradas = [];
  $("terminal").textContent = "Presiona ▶ Run Python File para ejecutar el ejercicio.";
  $("estadoTerminal").textContent = "listo";
}

function pintarTerminal(salida, esperando) {
  const terminal = $("terminal");
  terminal.replaceChildren();

  let texto = PROMPT + "python " + actividadActual.unidad + "\\" + actividadActual.archivo + "\n" + salida;
  if (!esperando) {
    if (salida !== "" && !salida.endsWith("\n")) texto += "\n";
    texto += PROMPT;
  }
  terminal.append(document.createTextNode(texto));

  if (esperando) {
    const caja = document.createElement("input");
    caja.type = "text";
    caja.autocomplete = "off";
    caja.addEventListener("keydown", (evento) => {
      if (evento.key === "Enter") {
        entradas.push(caja.value);
        correrPrograma();
      }
    });
    terminal.append(caja);
    caja.focus();
  }
  terminal.scrollTop = terminal.scrollHeight;
}

$("terminal").addEventListener("click", () => {
  const caja = $("terminal").querySelector("input");
  if (caja) caja.focus();
});

async function correrPrograma() {
  const caja = $("terminal").querySelector("input");
  if (caja) caja.disabled = true;
  $("ejecutar").disabled = true;
  $("estadoTerminal").textContent = "ejecutando…";

  try {
    const datos = await enviarJson("/api/ejecutar", {
      unidad: actividadActual.unidad,
      archivo: actividadActual.archivo,
      entradas: entradas,
    });
    pintarTerminal(datos.salida, datos.esperando);

    if (datos.esperando) {
      $("estadoTerminal").textContent = "esperando un dato";
    } else {
      $("estadoTerminal").textContent = datos.ok ? "finalizado" : "terminó con error";
      marcarProbado(actividadActual);
    }
  } catch (error) {
    $("terminal").textContent = "No se pudo ejecutar el programa: " + error.message;
    $("estadoTerminal").textContent = "error";
  } finally {
    $("ejecutar").disabled = false;
  }
}

function marcarProbado(actividad) {
  const clave = actividad.archivo + actividad.unidad;
  if (!probados.includes(clave)) probados.push(clave);
  const boton = document.querySelector('.activity[data-archivo="' + actividad.archivo + '"]');
  if (boton) boton.classList.add("tested");
}

$("ejecutar").addEventListener("click", () => {
  entradas = [];
  correrPrograma();
});

$("limpiar").addEventListener("click", reiniciarTerminal);

async function cargarCodigoHola() {
  if ($("codigoHola").children.length > 0) return;
  try {
    const datos = await pedirJson("/api/codigo/UNIDAD3/holamundoGUI.py");
    mostrarCodigo($("codigoHola"), datos.codigo);
  } catch (error) {
    $("codigoHola").textContent = "No se pudo mostrar el archivo.";
  }
}

$("probarHola").addEventListener("click", () => {
  $("marcoHola").src = "/hola";
  $("urlHola").textContent = location.host + "/hola";
});

$("limpiarHola").addEventListener("click", () => {
  $("marcoHola").src = "about:blank";
  $("urlHola").textContent = "about:blank";
});

function limpiarErrores() {
  document.querySelectorAll(".field-error").forEach((elemento) => {
    elemento.textContent = "";
  });
}

function mostrarErrores(errores) {
  $("nameError").textContent = errores.nombre || "";
  $("typeError").textContent = errores.tipo || "";
  $("quantityError").textContent = errores.cantidad || "";
}

async function cargarPerifericos() {
  try {
    const datos = await pedirJson("/api/perifericos");
    $("recordList").replaceChildren();
    datos.registros.forEach((registro) => {
      const item = document.createElement("li");
      item.textContent = registro.cantidad + " × " + registro.tipo + ": " + registro.nombre;
      $("recordList").append(item);
    });
    $("recordCount").textContent = datos.total + " registros · " + datos.piezas + " piezas";
  } catch (error) {
    $("recordCount").textContent = "No se pudo cargar la lista";
  }
}

$("deviceForm").addEventListener("submit", async (evento) => {
  evento.preventDefault();
  limpiarErrores();
  const datosFormulario = Object.fromEntries(new FormData($("deviceForm")).entries());

  $("saveButton").disabled = true;
  mostrarEstado($("formStatus"), "Guardando…");

  try {
    const datos = await enviarJson("/api/perifericos", datosFormulario);
    mostrarEstado($("formStatus"), datos.mensaje, "success");
    $("deviceForm").reset();
    await cargarPerifericos();
  } catch (error) {
    mostrarEstado($("formStatus"), error.message, "error");
    mostrarErrores((error.datos && error.datos.errores) || {});
  } finally {
    $("saveButton").disabled = false;
  }
});

function pintarMovimientos(movimientos) {
  $("listaMovimientos").replaceChildren();
  if (movimientos.length === 0) {
    const vacio = document.createElement("li");
    vacio.textContent = "Todavía no hay movimientos.";
    $("listaMovimientos").append(vacio);
    return;
  }
  movimientos.forEach((mov) => {
    const item = document.createElement("li");
    item.className = mov.tipo === "Depósito" ? "good" : "bad";
    item.textContent = mov.tipo + ": $" + mov.monto.toFixed(2);
    const saldo = document.createElement("small");
    saldo.textContent = "Saldo después: $" + mov.saldo.toFixed(2);
    item.append(saldo);
    $("listaMovimientos").append(item);
  });
}

function mostrarPantalla(texto, saldo) {
  $("pantallaTexto").textContent = texto;
  $("pantallaSaldo").textContent = "$" + saldo.toFixed(2);
}

async function cargarCajero() {
  try {
    const datos = await pedirJson("/api/cajero");
    $("menuCajero").replaceChildren();
    datos.menu.forEach((item) => {
      const boton = document.createElement("button");
      boton.type = "button";
      boton.textContent = item.opcion + ". " + item.texto;
      boton.dataset.opcion = item.opcion;
      $("menuCajero").append(boton);
    });
    pintarMovimientos(datos.movimientos);
    mostrarPantalla("Elige una opción.", datos.saldo);
    prepararOpcion("");
    mostrarEstado($("estadoCajero"), "");
  } catch (error) {
    mostrarEstado($("estadoCajero"), "No se pudo cargar el cajero.", "error");
  }
}

function prepararOpcion(opcion) {
  opcionCajero = opcion;
  $("menuCajero").querySelectorAll("button").forEach((boton) => {
    boton.classList.toggle("selected", boton.dataset.opcion === opcion);
  });

  const pideMonto = opcion === "2" || opcion === "3";
  $("montoCajero").disabled = !pideMonto;
  $("aceptarCajero").disabled = !pideMonto;
  $("montoCajero").value = "";
  if (pideMonto) $("montoCajero").focus();
}

$("menuCajero").addEventListener("click", (evento) => {
  const boton = evento.target.closest("button[data-opcion]");
  if (!boton) return;

  const opcion = boton.dataset.opcion;
  mostrarEstado($("estadoCajero"), "");
  prepararOpcion(opcion);
  if (opcion === "2") {
    $("pantallaTexto").textContent = "Escribe el monto a depositar.";
  } else if (opcion === "3") {
    $("pantallaTexto").textContent = "Escribe el monto a retirar.";
  } else {
    usarCajero();
  }
});

async function usarCajero() {
  const opcion = opcionCajero;
  $("aceptarCajero").disabled = true;

  try {
    const datos = await enviarJson("/api/cajero", {opcion: opcion, monto: $("montoCajero").value});
    pintarMovimientos(datos.movimientos);
    mostrarPantalla(datos.mensaje, datos.saldo);
    prepararOpcion("");

    if (datos.salir) {
      abrirVentana("Cajero automático", datos.mensaje, () => abrirVista("inicio"), false);
    }
  } catch (error) {
    mostrarEstado($("estadoCajero"), error.message, "error");
    $("aceptarCajero").disabled = false;
    $("montoCajero").focus();
  }
}

$("aceptarCajero").addEventListener("click", usarCajero);

$("montoCajero").addEventListener("keydown", (evento) => {
  if (evento.key === "Enter" && !$("aceptarCajero").disabled) usarCajero();
});

function abrirVentana(titulo, mensaje, funcionAceptar, conCancelar) {
  $("ventanaTitulo").textContent = titulo;
  $("ventanaMensaje").textContent = mensaje;
  $("ventanaCancelar").hidden = !conCancelar;
  alAceptarVentana = funcionAceptar;
  $("ventanaFondo").hidden = false;
  $("ventanaAceptar").focus();
}

function cerrarVentana() {
  $("ventanaFondo").hidden = true;
  alAceptarVentana = null;
}

$("ventanaAceptar").addEventListener("click", () => {
  const funcion = alAceptarVentana;
  cerrarVentana();
  if (funcion) funcion();
});

$("ventanaCancelar").addEventListener("click", cerrarVentana);
$("ventanaCerrar").addEventListener("click", cerrarVentana);

$("acercaDe").addEventListener("click", () => {
  abrirVentana(
    "Acerca del proyecto",
    "Proyecto integrador de Laboratorio de Introducción a la Programación. Alumno: Angel Valadez Torres, grupo 1B, Ingeniería de Software, UAZ. Profesor: Dr. Alejandro Morgan Morgan Benita.",
    null,
    false
  );
});

cargarConfiguracion();
