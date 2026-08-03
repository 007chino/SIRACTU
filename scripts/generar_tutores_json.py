#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Convierte el Excel de distribucion de tutoria academica (Excel: docente ->
lista de tutorandos con codigo) en un JSON local codigo -> tutor.

Uso:
    python scripts/generar_tutores_json.py

Entrada:  DistribuciónTutoriaacademica_2026-I (2).xlsx (raiz del proyecto)
Salida:   src/data/tutores.json (NO se sube a git; ver .gitignore)
"""
import json
import os

import openpyxl

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXCEL_ENTRADA = os.path.join(RAIZ, "DistribuciónTutoriaacademica_2026-I (2).xlsx")
JSON_SALIDA = os.path.join(RAIZ, "src", "data", "tutores.json")


def generar():
    wb = openpyxl.load_workbook(EXCEL_ENTRADA, data_only=True)
    ws = wb["Expedientes"]

    tutores = {}
    docente_actual = None

    for fila in ws.iter_rows(values_only=True):
        n, codigo, nombre = fila[0], fila[1], fila[2]

        # Fila "Docente" seguida del nombre del tutor en la siguiente fila
        if codigo == "Docente":
            docente_actual = None
            continue

        # Fila con solo el nombre del docente (n=None, nombre=None)
        if n is None and codigo not in (None, "Tutorandos", "Código", "Código") and nombre is None:
            docente_actual = codigo
            continue

        # Fila de tutorando: N, Codigo, Apellido Nombre
        if isinstance(n, int) and codigo and nombre and docente_actual:
            tutores[str(codigo)] = {
                "tutor": docente_actual,
                "estudiante": nombre,
            }

    os.makedirs(os.path.dirname(JSON_SALIDA), exist_ok=True)
    with open(JSON_SALIDA, "w", encoding="utf-8") as f:
        json.dump(tutores, f, ensure_ascii=False, indent=2, sort_keys=True)

    print(f"Generado: {JSON_SALIDA}")
    print(f"Total de estudiantes indexados: {len(tutores)}")


if __name__ == "__main__":
    generar()
