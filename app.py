#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
SIRACTU v3.0 - Interfaz Web (Flask)
Universidad Nacional de San Antonio Abad del Cusco - UNSAAC
"""

from flask import Flask, render_template, request, jsonify
import sys
import os
from datetime import datetime

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))

from REPOSITORIO_TECNICO_SIRACTU import SIRACTU_Bot

app = Flask(__name__)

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


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    consulta = data.get("mensaje", "").strip()

    if not consulta:
        return jsonify({"respuesta": "Por favor escribe una consulta.", "categoria": "", "confianza": 0})

    resultado, confianza = bot.kb.buscar(consulta)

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
                "Contacto directo UNSAAC:\n"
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
        })


if __name__ == "__main__":
    print("\n SIRACTU UNSAAC corriendo en: http://127.0.0.1:5000\n")
    app.run(debug=True, port=5000)
