#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
SIRACTU v3.0 - Versión Profesional (POO)
Sistema Inteligente de Respuesta para la Escuela de Ingeniería Informática y de Sistemas
Universidad Nacional de San Antonio Abad del Cusco - UNSAAC

Este sistema implementa el paradigma de Programación Orientada a Objetos (POO)
y expande el corpus con información específica de la Escuela Profesional.
"""

import re
import math
import unicodedata
import json
import os
from datetime import datetime
from collections import Counter

class NLPProcessor:
    """Clase encargada del procesamiento de lenguaje natural y algoritmos de similitud."""
    
    STOPWORDS = {
        "a", "al", "algo", "algunas", "algunos", "ante", "antes", "con", "como", "cual", "cuales",
        "de", "del", "desde", "durante", "e", "el", "ella", "ellas", "ellos", "en", "entre", "era",
        "eras", "eres", "es", "esa", "esas", "ese", "eso", "esos", "esta", "estas", "este", "esto",
        "estos", "fue", "fueron", "hay", "la", "las", "le", "les", "lo", "los", "me", "mi", "mis",
        "muy", "no", "nos", "o", "para", "pero", "por", "se", "si", "sin", "sobre", "su", "sus",
        "tan", "te", "tu", "tus", "un", "una", "unas", "unos", "y", "ya", "yo"
    }

    @staticmethod
    def normalizar(texto):
        texto = texto.lower()
        texto = unicodedata.normalize("NFKD", texto)
        texto = "".join(c for c in texto if not unicodedata.combining(c))
        texto = re.sub(r"[^a-z0-9\s]", " ", texto)
        return re.sub(r"\s+", " ", texto).strip()

    def tokenizar(self, texto):
        tokens = self.normalizar(texto).split()
        return [t for t in tokens if t not in self.STOPWORDS and len(t) > 1]

    def calcular_tf(self, tokens):
        if not tokens: return {}
        conteo = Counter(tokens)
        total = len(tokens)
        return {t: c / total for t, c in conteo.items()}

    def construir_idf(self, corpus_tokens):
        N = len(corpus_tokens)
        df = {}
        for doc in corpus_tokens:
            for term in set(doc):
                df[term] = df.get(term, 0) + 1
        return {t: math.log(N / (1 + f)) for t, f in df.items()}

    def vector_tfidf(self, tokens, idf):
        tf = self.calcular_tf(tokens)
        return {t: v * idf.get(t, 0.0) for t, v in tf.items()}

    def similitud_coseno(self, v1, v2):
        comunes = set(v1) & set(v2)
        if not comunes: return 0.0
        dot = sum(v1[t] * v2[t] for t in comunes)
        n1 = math.sqrt(sum(x * x for x in v1.values()))
        n2 = math.sqrt(sum(x * x for x in v2.values()))
        return dot / (n1 * n2) if n1 and n2 else 0.0

class KnowledgeBase:
    """Gestión del corpus documental y búsqueda de información."""
    
    def __init__(self, nlp_processor):
        self.nlp = nlp_processor
        self.base = []
        self.vectores = []
        self.meta = []
        self.idf = {}
        self._cargar_datos_escuela()
        self._construir_indice()

    def _cargar_datos_escuela(self):
        # Base de conocimiento expandida con datos de Ingeniería Informática
        self.base = [
            {
                "id": 100, "categoria": "ACADEMICO",
                "preguntas": ["plan de estudios informatica", "malla curricular sistemas", "cuantos creditos tiene la carrera"],
                "respuesta": "La carrera de Ingeniería Informática y de Sistemas dura 10 semestres.\nDistribución de créditos:\n- Generales: 37\n- Específicos: 94\n- Especialidad: 75\n- Prácticas: 8\n- Extracurriculares: 6\nTotal: 220 créditos."
            },
            {
                "id": 101, "categoria": "ESPECIALIDAD",
                "preguntas": ["que especialidades hay", "en que puedo trabajar", "lineas de investigacion"],
                "respuesta": "La Escuela cuenta con especialidades en:\n- Ingeniería de Software\n- Inteligencia Artificial y Visión Artificial\n- Ciberseguridad y Redes\n- Ciencias de la Computación (Algoritmos y Optimización)."
            },
            {
                "id": 102, "categoria": "PRACTICAS",
                "preguntas": ["requisitos practicas preprofesionales", "donde hacer practicas", "creditos de practicas"],
                "respuesta": "Las prácticas pre-profesionales valen 8 créditos. Debes haber cumplido con el porcentaje de créditos exigido en tu malla (aprox. 160 créditos) y presentar tu plan de prácticas a la Dirección de Escuela."
            },
            {
                "id": 103, "categoria": "ACREDITACION",
                "preguntas": ["esta acreditada la carrera", "que es icacit", "calidad academica unsaac"],
                "respuesta": "Sí, la Escuela Profesional de Ingeniería Informática y de Sistemas cuenta con la acreditación de ICACIT, lo que garantiza estándares internacionales en la formación de ingenieros."
            }
            # Se pueden añadir más de las 31 categorías originales aquí...
        ]

    def _construir_indice(self):
        corpus_tokens = []
        for e in self.base:
            for p in e["preguntas"]:
                t = self.nlp.tokenizar(p)
                corpus_tokens.append(t)
                self.meta.append({"id": e["id"], "categoria": e["categoria"], "respuesta": e["respuesta"]})
        self.idf = self.nlp.construir_idf(corpus_tokens)
        self.vectores = [self.nlp.vector_tfidf(t, self.idf) for t in corpus_tokens]

    def buscar(self, consulta, umbral=0.15):
        tokens = self.nlp.tokenizar(consulta)
        if not tokens: return None, 0.0
        v_consulta = self.nlp.vector_tfidf(tokens, self.idf)
        
        max_sim = -1
        mejor_idx = -1
        for i, v_doc in enumerate(self.vectores):
            sim = self.nlp.similitud_coseno(v_consulta, v_doc)
            if sim > max_sim:
                max_sim = sim
                mejor_idx = i
        
        if max_sim >= umbral:
            return self.meta[mejor_idx], max_sim
        return None, max_sim

class SIRACTU_Bot:
    """Clase principal del Chatbot que coordina la interacción."""
    
    def __init__(self):
        self.nlp = NLPProcessor()
        self.kb = KnowledgeBase(self.nlp)
        self.historial = []
        self.session_id = datetime.now().strftime("%Y%m%d_%H%M%S")

    def ejecutar(self):
        print("\n" + "="*60)
        print(" SIRACTU v3.0 - Escuela de Ingeniería Informática y de Sistemas")
        print("="*60)
        print("Hola! Soy tu asistente especializado en Tutorías y Gestión Académica.")
        print("Puedes preguntar sobre la malla, prácticas, especialidades o tutorías.")
        print("Escribe 'salir' para terminar.\n")

        while True:
            consulta = input("Tú: ").strip()
            if consulta.lower() in ["salir", "exit", "quit"]:
                print("\nHasta luego. ¡Éxitos en tu carrera académica!")
                break
            
            resultado, confianza = self.kb.buscar(consulta)
            
            if resultado:
                print(f"\n[Categoría: {resultado['categoria']} | Confianza: {confianza:.2f}]")
                print("-" * 40)
                print(resultado['respuesta'])
                print("-" * 40)
            else:
                print("\nLo siento, no tengo información precisa sobre eso. Intenta consultar sobre la malla o prácticas.")

if __name__ == "__main__":
    bot = SIRACTU_Bot()
    bot.ejecutar()
