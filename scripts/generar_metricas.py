#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Imprime un reporte de metricas de resolucion de SIRACTU en consola."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src"))

from metricas import calcular_metricas_completas


def main():
    m = calcular_metricas_completas()

    print("=" * 60)
    print(" METRICAS DE RESOLUCION - SIRACTU")
    print("=" * 60)

    if m["total"] == 0:
        print("Aun no hay interacciones registradas en sesiones_log.txt.")
        return

    print(f"\nTotal de consultas registradas : {m['total']}")
    print(f"Resueltas automaticamente       : {m['respondidas']} ({m['tasa_resolucion']:.1f}%)")
    print(f"Confianza promedio              : {m['confianza_promedio']:.2f}")
    print(f"Tickets escalados a tutor       : {len(m['tickets'])} (pendientes: {m['tickets_pendientes']})")

    print("\n--- Por categoria ---")
    for c in m["por_categoria"]:
        print(f"  {c['categoria']:20s} | {c['total']:3d} consultas | "
              f"{c['tasa_resolucion']:5.1f}% resueltas | confianza prom. {c['confianza_promedio']:.2f}")

    if m["top_fallos"]:
        print("\n--- Consultas que mas fallan (candidatas a nuevas entradas del corpus) ---")
        for consulta, veces in m["top_fallos"]:
            print(f"  x{veces}  {consulta}")

    if m["tickets"]:
        print("\n--- Tickets escalados a tutor ---")
        for t in m["tickets"]:
            print(f"  [{t['estado']:10s}] {t['consulta']} -> {t['tutor']} (codigo: {t['codigo']})")


if __name__ == "__main__":
    main()
