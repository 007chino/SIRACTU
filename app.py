#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
SIRACTU v3.0 - Interfaz Web (Flask)
Universidad Nacional de San Antonio Abad del Cusco - UNSAAC
"""

from flask import Flask, render_template, request, jsonify, session, Response
import sys
import os
from datetime import datetime
from xml.sax.saxutils import escape as xml_escape

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))

from REPOSITORIO_TECNICO_SIRACTU import SIRACTU_Bot
from metricas import calcular_metricas_completas

app = Flask(__name__)
# Necesario para flask.session (cookie firmada por navegador) - cada
# visitante tiene su propia sesion, aislada de la de los demas. En
# produccion, fijar SIRACTU_SECRET_KEY como variable de entorno estable
# (si no, cada reinicio del servidor invalida las sesiones abiertas).
app.secret_key = os.environ.get("SIRACTU_SECRET_KEY", os.urandom(24))

LOG_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sesiones_log.txt")

bot = SIRACTU_Bot()

with open(LOG_PATH, "a", encoding="utf-8") as f:
    f.write("\n" + "=" * 60 + "\n")
    f.write(f"SESION: {bot.session_id}\n")
    f.write(f"INICIO: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    f.write("=" * 60 + "\n")

print(f"SIRACTU UNSAAC iniciado: {len(bot.kb.base)} entradas, {len(bot.kb.vectores)} variantes")


def registrar_interaccion(consulta, categoria, confianza, respondida):
    with open(LOG_PATH, "a", encoding="utf-8") as f:
        f.write(f"[{datetime.now().strftime('%H:%M:%S')}] CONSULTA    : {consulta}\n")
        f.write(f"       CATEGORIA   : {categoria}\n")
        f.write(f"       CONFIANZA   : {confianza:.2f}\n")
        f.write(f"       RESPONDIDA  : {'SI' if respondida else 'NO'}\n")


# ── Canal WhatsApp (Twilio Sandbox) ──────────────────────────────
# WhatsApp no tiene cookies de navegador, asi que la memoria por usuario
# (codigo de estudiante, ultima consulta sin responder) se guarda aqui,
# indexada por numero de telefono -- NUNCA en atributos de `bot`, que es
# una unica instancia compartida por todos los canales (ver nota en
# /chat). Es un dict en memoria: se reinicia si el servidor se reinicia.
_sesiones_whatsapp = {}


def _sesion_whatsapp(numero):
    return _sesiones_whatsapp.setdefault(
        numero, {"codigo_estudiante": None, "ultima_consulta_sin_responder": None, "saludado": False}
    )


def _twiml(texto):
    xml = f"<?xml version='1.0' encoding='UTF-8'?><Response><Message>{xml_escape(texto)}</Message></Response>"
    return Response(xml, mimetype="text/xml")


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/recordatorios")
def recordatorios():
    mensaje = bot.recordatorios.mensaje()
    return jsonify({"mensaje": mensaje})


@app.route("/metricas")
def metricas():
    return render_template("metricas.html", m=calcular_metricas_completas())


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    consulta = data.get("mensaje", "").strip()

    if not consulta:
        return jsonify({"respuesta": "Por favor escribe una consulta.", "categoria": "", "confianza": 0})

    codigo_detectado = bot.tutores.extraer_codigo(consulta)
    if codigo_detectado:
        session["codigo_estudiante"] = codigo_detectado

    resultado, confianza = bot.buscar_respuesta(consulta, codigo_conocido=session.get("codigo_estudiante"))

    if resultado:
        registrar_interaccion(consulta, resultado["categoria"], confianza, True)
        nivel = "Alta" if confianza >= 0.5 else "Media" if confianza >= 0.25 else "Baja"
        return jsonify({
            "respuesta": resultado["respuesta"],
            "categoria": resultado["categoria"],
            "confianza": round(confianza, 2),
            "nivel": nivel,
            "sugerencias": [],
            "encontrado": True,
        })
    else:
        registrar_interaccion(consulta, "SIN_CATEGORIA", confianza, False)
        return jsonify({
            "respuesta": (
                "No encontre una respuesta precisa para tu consulta.\n\n"
                "Puedes enviarla a un tutor humano con el formulario de abajo, "
                "o contactar directamente:\n"
                "  Telefono : 084-222271 / 51.84.232398\n"
                "  Portal   : servicios.unsaac.edu.pe\n"
                "  Web      : www.unsaac.edu.pe\n"
                "  Presencial: Av. De la Cultura Nro. 733, Cusco"
            ),
            "categoria": "",
            "confianza": round(confianza, 2),
            "nivel": "Baja",
            "sugerencias": [],
            "encontrado": False,
            "escalable": True,
            "consulta_original": consulta,
        })


@app.route("/whatsapp", methods=["POST"])
def whatsapp():
    """Webhook de Twilio Sandbox for WhatsApp. Twilio manda form-encoded
    (no JSON): 'From' (ej. 'whatsapp:+51987654321') y 'Body' (el texto)."""
    numero = request.form.get("From", "desconocido")
    consulta = request.form.get("Body", "").strip()
    sesion = _sesion_whatsapp(numero)

    if not consulta:
        return _twiml("Escribe tu consulta sobre tutorías UNSAAC.")

    if consulta.lower().startswith("escalar") and sesion["ultima_consulta_sin_responder"]:
        codigo = bot.tutores.extraer_codigo(consulta) or sesion["codigo_estudiante"]
        mensaje = bot.escalar_a_tutor(sesion["ultima_consulta_sin_responder"], codigo)
        sesion["ultima_consulta_sin_responder"] = None
        return _twiml(mensaje)

    codigo_detectado = bot.tutores.extraer_codigo(consulta)
    if codigo_detectado:
        sesion["codigo_estudiante"] = codigo_detectado

    resultado, confianza = bot.buscar_respuesta(consulta, codigo_conocido=sesion["codigo_estudiante"])

    if resultado:
        registrar_interaccion(consulta, resultado["categoria"], confianza, True)
        sesion["ultima_consulta_sin_responder"] = None
        texto = resultado["respuesta"]
    else:
        registrar_interaccion(consulta, "SIN_CATEGORIA", confianza, False)
        sesion["ultima_consulta_sin_responder"] = consulta
        texto = (
            "No encontré una respuesta precisa para tu consulta.\n"
            "Escribe 'escalar' seguido de tu código de estudiante para que un "
            "tutor humano la revise, o contacta: 084-222271 / www.unsaac.edu.pe"
        )

    # Recordatorio proactivo solo la primera vez que este numero escribe
    # desde que arrancó el servidor (equivalente al mensaje de bienvenida
    # del CLI/web, ver RecordatorioProactivo).
    if not sesion["saludado"]:
        sesion["saludado"] = True
        recordatorio = bot.recordatorios.mensaje()
        if recordatorio:
            texto = recordatorio + "\n\n" + texto

    return _twiml(texto)


@app.route("/escalar", methods=["POST"])
def escalar():
    data = request.get_json()
    consulta = data.get("mensaje", "").strip()
    codigo = data.get("codigo", "").strip() or session.get("codigo_estudiante")

    if not consulta:
        return jsonify({"respuesta": "No se recibió ninguna consulta para escalar."})

    mensaje = bot.escalar_a_tutor(consulta, codigo)
    return jsonify({"respuesta": mensaje})


if __name__ == "__main__":
    print("\n SIRACTU UNSAAC corriendo en: http://127.0.0.1:5000\n")
    app.run(debug=True, port=5000)
