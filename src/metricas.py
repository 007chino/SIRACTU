#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Métricas de resolución de SIRACTU.

Lee sesiones_log.txt (cada consulta hecha al bot) y escalamientos_log.txt
(tickets enviados a un tutor humano) para calcular tasa de resolución
autónoma, desglose por categoría y las consultas que más fallan — estas
últimas son candidatas directas a nuevas entradas del corpus.

Solo usa la biblioteca estándar de Python, igual que el motor principal.
"""
import os
import re
from collections import Counter, defaultdict

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUTA_SESIONES = os.path.join(RAIZ, "sesiones_log.txt")
RUTA_ESCALAMIENTOS = os.path.join(RAIZ, "escalamientos_log.txt")

PATRON_INTERACCION = re.compile(
    r"CONSULTA\s*:\s*(?P<consulta>.+?)\s*\n"
    r"\s*CATEGORIA\s*:\s*(?P<categoria>.+?)\s*\n"
    r"\s*CONFIANZA\s*:\s*(?P<confianza>[\d.]+)\s*\n"
    r"\s*RESPONDIDA\s*:\s*(?P<respondida>SI|NO)"
)

PATRON_TICKET = re.compile(
    r"CONSULTA\s*:\s*(?P<consulta>.+?)\s*\n"
    r"CODIGO_ESTUDIANTE\s*:\s*(?P<codigo>.+?)\s*\n"
    r"TUTOR_ASIGNADO\s*:\s*(?P<tutor>.+?)\s*\n"
    r"ESTADO\s*:\s*(?P<estado>.+?)\s*\n"
)


def parsear_sesiones(ruta=None):
    ruta = ruta or RUTA_SESIONES
    if not os.path.exists(ruta):
        return []
    with open(ruta, "r", encoding="utf-8") as f:
        contenido = f.read()
    return [
        {
            "consulta": m["consulta"],
            "categoria": m["categoria"],
            "confianza": float(m["confianza"]),
            "respondida": m["respondida"] == "SI",
        }
        for m in (m.groupdict() for m in PATRON_INTERACCION.finditer(contenido))
    ]


def parsear_escalamientos(ruta=None):
    ruta = ruta or RUTA_ESCALAMIENTOS
    if not os.path.exists(ruta):
        return []
    with open(ruta, "r", encoding="utf-8") as f:
        contenido = f.read()
    return [m.groupdict() for m in PATRON_TICKET.finditer(contenido)]


def calcular_metricas(interacciones):
    total = len(interacciones)
    if total == 0:
        return {"total": 0}

    respondidas = sum(1 for i in interacciones if i["respondida"])
    confianza_promedio = sum(i["confianza"] for i in interacciones) / total

    acumulado = defaultdict(lambda: {"total": 0, "respondidas": 0, "confianza_sum": 0.0})
    for i in interacciones:
        c = acumulado[i["categoria"]]
        c["total"] += 1
        c["respondidas"] += int(i["respondida"])
        c["confianza_sum"] += i["confianza"]

    por_categoria = sorted(
        (
            {
                "categoria": cat,
                "total": d["total"],
                "tasa_resolucion": d["respondidas"] / d["total"] * 100,
                "confianza_promedio": d["confianza_sum"] / d["total"],
            }
            for cat, d in acumulado.items()
        ),
        key=lambda d: -d["total"],
    )

    fallos = Counter(i["consulta"] for i in interacciones if not i["respondida"])

    return {
        "total": total,
        "respondidas": respondidas,
        "tasa_resolucion": respondidas / total * 100,
        "confianza_promedio": confianza_promedio,
        "por_categoria": por_categoria,
        "top_fallos": fallos.most_common(10),
    }


def calcular_metricas_completas():
    interacciones = parsear_sesiones()
    tickets = parsear_escalamientos()
    metricas = calcular_metricas(interacciones)
    metricas["tickets"] = tickets
    metricas["tickets_pendientes"] = sum(1 for t in tickets if t["estado"] == "PENDIENTE")
    return metricas
