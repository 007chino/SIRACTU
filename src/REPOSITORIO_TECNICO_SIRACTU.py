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
        self.base = [
            # ── ACADÉMICO ────────────────────────────────────────────
            {
                "id": 100, "categoria": "ACADEMICO",
                "preguntas": ["plan de estudios informatica", "malla curricular sistemas",
                              "cuantos creditos tiene la carrera", "cuanto dura la carrera",
                              "semestres ingenieria informatica"],
                "respuesta": "La carrera de Ingeniería Informática y de Sistemas dura 10 semestres.\nDistribución de créditos:\n- Generales: 37\n- Específicos: 94\n- Especialidad: 75\n- Prácticas: 8\n- Extracurriculares: 6\nTotal: 220 créditos."
            },
            {
                "id": 101, "categoria": "ESPECIALIDAD",
                "preguntas": ["que especialidades hay", "en que puedo trabajar",
                              "lineas de investigacion", "areas de la carrera",
                              "que hace un ingeniero informatico"],
                "respuesta": "La Escuela cuenta con especialidades en:\n- Ingeniería de Software\n- Inteligencia Artificial y Visión Artificial\n- Ciberseguridad y Redes\n- Ciencias de la Computación (Algoritmos y Optimización)."
            },
            {
                "id": 102, "categoria": "PRACTICAS",
                "preguntas": ["requisitos practicas preprofesionales", "donde hacer practicas",
                              "creditos de practicas", "como tramitar practicas",
                              "practicas pre profesionales informatica"],
                "respuesta": "Las prácticas pre-profesionales valen 8 créditos. Debes haber cumplido con el porcentaje de créditos exigido en tu malla (aprox. 160 créditos) y presentar tu plan de prácticas a la Dirección de Escuela."
            },
            {
                "id": 103, "categoria": "ACREDITACION",
                "preguntas": ["esta acreditada la carrera", "que es icacit",
                              "calidad academica unsaac", "acreditacion ingenieria informatica"],
                "respuesta": "Sí, la Escuela Profesional de Ingeniería Informática y de Sistemas cuenta con la acreditación de ICACIT, lo que garantiza estándares internacionales en la formación de ingenieros."
            },
            # ── TUTORÍA — DEFINICIÓN Y BASES ────────────────────────
            {
                "id": 200, "categoria": "TUTORIA",
                "preguntas": ["que es la tutoria academica", "que es tutoria",
                              "definicion tutoria unsaac", "en que consiste la tutoria"],
                "respuesta": "La tutoría académica en la UNSAAC es un proceso permanente de acompañamiento durante la formación de los estudiantes, que se concreta mediante la atención personalizada o grupal que brindan los docentes, buscando orientarlos y proporcionarles seguimiento en su trayectoria académica."
            },
            {
                "id": 201, "categoria": "TUTORIA",
                "preguntas": ["para que sirve la tutoria", "objetivo de la tutoria",
                              "beneficios de la tutoria", "que ofrece la tutoria"],
                "respuesta": "La tutoría sirve para orientar a los estudiantes en los aspectos psicosociales, cognitivos y afectivos del aprendizaje, con el fin de fortalecer su formación integral y asegurar su permanencia y culminación de la carrera universitaria."
            },
            {
                "id": 202, "categoria": "TUTORIA",
                "preguntas": ["base legal tutoria unsaac", "reglamento de tutoria",
                              "resolucion tutoria", "norma tutoria universitaria"],
                "respuesta": "La base legal de la tutoría académica se sustenta en la Ley Universitaria 30220 artículo 87.5 y en el Estatuto de la UNSAAC artículo 195.5. El reglamento fue aprobado por Resolución Nro. CU-0220-2017-UNSAAC del 24 de mayo de 2017."
            },
            {
                "id": 203, "categoria": "TUTORIA",
                "preguntas": ["fines de la tutoria", "finalidad tutoria academica",
                              "proposito de la tutoria"],
                "respuesta": "La tutoría tiene como finalidad primordial cuidar que la enseñanza-aprendizaje, la profesionalización y la investigación científica se realicen en el pregrado en un marco de excelencia integral y sostenible. Se reconoce como carga académica no lectiva y es una actividad de responsabilidad social de la UNSAAC."
            },
            {
                "id": 204, "categoria": "TUTORIA",
                "preguntas": ["objetivos de la tutoria", "metas de la tutoria",
                              "que busca la tutoria academica"],
                "respuesta": "Los objetivos de la tutoría son implementar un sistema que integre la actividad académica con calidad educativa, mejorar permanentemente la calidad en la formación profesional, proporcionar apoyo académico integral según las necesidades e intereses de los estudiantes, y contribuir a reducir la deserción estudiantil."
            },
            {
                "id": 205, "categoria": "TUTORIA",
                "preguntas": ["tutoria mejora rendimiento", "como ayuda la tutoria academicamente",
                              "tutoria y notas", "apoyo academico tutoria"],
                "respuesta": "La tutoría contribuye a elevar el aprovechamiento académico creando un ambiente que propicia la adopción de valores, actitudes y hábitos positivos. Promueve el desarrollo de habilidades intelectuales mediante estrategias de lectura, memoria, atención y estudio personalizado."
            },
            {
                "id": 206, "categoria": "TUTORIA",
                "preguntas": ["la tutoria es obligatoria", "debo ir a tutoria",
                              "tutoria obligatoria matricula condicionada"],
                "respuesta": "La tutoría es obligatoria para el estudiante con matrícula condicionada, al que se le debe asignar un tutor de manera obligatoria. Todos los demás estudiantes también tienen asignado un Tutor Académico desde el inicio de sus estudios."
            },
            {
                "id": 207, "categoria": "TUTORIA",
                "preguntas": ["cuando inicio la tutoria unsaac", "desde cuando existe tutoria",
                              "implementacion tutoria 2017"],
                "respuesta": "La actividad de tutoría académica se implementó en la UNSAAC a partir del Semestre Académico 2017-II, según lo dispuesto en el reglamento aprobado el 24 de mayo de 2017 mediante Resolución CU-0220-2017-UNSAAC."
            },
            # ── TUTORÍA — TUTOR Y TUTORADO ──────────────────────────
            {
                "id": 210, "categoria": "TUTORIA",
                "preguntas": ["quien es el tutor academico", "que es un tutor",
                              "perfil del tutor unsaac", "docente tutor"],
                "respuesta": "El tutor es el docente universitario con régimen de tiempo completo o dedicación exclusiva, acreditado para promover la formación integral de sus tutorados en los campos del conocimiento, habilidades y valores éticos."
            },
            {
                "id": 211, "categoria": "TUTORIA",
                "preguntas": ["quien es el tutorado", "que es un tutorado",
                              "estudiante tutorado", "alumno en tutoria"],
                "respuesta": "El tutorado es el estudiante universitario que recibe el acompañamiento y orientación del tutor a lo largo de su formación en la UNSAAC desde su ingreso hasta la culminación del pregrado."
            },
            {
                "id": 212, "categoria": "TUTORIA",
                "preguntas": ["cuantos estudiantes puede tener un tutor", "limite tutorados por tutor",
                              "maximo alumnos por tutor"],
                "respuesta": "El número de tutorados por cada profesor no supera los veinticinco estudiantes en la medida de lo posible. Si no fuese posible, puede aumentarse el número o utilizarse docentes becarios bajo la supervisión de un profesor ordinario."
            },
            {
                "id": 213, "categoria": "TUTORIA",
                "preguntas": ["desde cuando asignan tutor", "cuando me asignan tutor",
                              "primer semestre tutor asignado"],
                "respuesta": "Los estudiantes son asignados a sus correspondientes tutores en el primer semestre de sus estudios y mantienen esa asignación hasta la culminación del plan curricular de la escuela profesional."
            },
            {
                "id": 214, "categoria": "TUTORIA",
                "preguntas": ["como cambiar de tutor", "puedo cambiar mi tutor",
                              "solicitud cambio tutor", "reasignacion tutor"],
                "respuesta": "Cualquier estudiante puede solicitar de forma razonada al Comité Tutorial de la Escuela el cambio de Tutor Académico. La solicitud se resuelve previa audiencia del tutor por el Comité, y en última instancia por el Vicerrectorado Académico."
            },
            {
                "id": 215, "categoria": "TUTORIA",
                "preguntas": ["tutor puede pedir cambio de estudiante", "reasignacion tutorados",
                              "solicitud tutor cambio alumno"],
                "respuesta": "Sí, el Tutor Académico puede solicitar cambios en la tutoría de estudiantes al Director de Escuela Profesional, quien solicita al Comité Tutorial correspondiente que resuelva sobre la reasignación de tutorías."
            },
            {
                "id": 216, "categoria": "TUTORIA",
                "preguntas": ["tutor confidencialidad", "privacidad informacion tutoria",
                              "datos personales tutoria", "el tutor puede divulgar informacion"],
                "respuesta": "Los Tutores Académicos tienen deber de confidencialidad respecto de la información que reciban de los estudiantes que no sea estrictamente necesaria para sus funciones. El tratamiento de datos debe respetar la normativa de Protección de Datos de Carácter Personal."
            },
            # ── TUTORÍA — FUNCIONAMIENTO ─────────────────────────────
            {
                "id": 220, "categoria": "TUTORIA",
                "preguntas": ["cuando se realiza la tutoria", "horario de tutoria",
                              "en que momento tutoria", "tutoria todo el semestre"],
                "respuesta": "La tutoría se realiza durante todo el periodo de profesionalización, desde el ingreso hasta la culminación de los estudios de pregrado. Se efectúa de manera personalizada organizando horarios en los que cada estudiante se presenta ante su docente tutor."
            },
            {
                "id": 221, "categoria": "TUTORIA",
                "preguntas": ["como se realiza la tutoria", "modalidad tutoria",
                              "entrevistas tutoria", "actividades tutoria"],
                "respuesta": "La tutoría se ejerce mediante entrevistas programadas, comentarios de trabajos u otras actividades útiles. El profesor organiza su atención tutorial de manera que se ajuste a la programación docente y contribuya a alcanzar los objetivos previstos con rigor y eficacia."
            },
            {
                "id": 222, "categoria": "TUTORIA",
                "preguntas": ["cuantas veces me reuno con el tutor", "frecuencia reuniones tutoria",
                              "sesiones tutoria semestre", "momentos clave tutoria"],
                "respuesta": "En cada semestre son fundamentales tres momentos clave: al comienzo del curso académico, después de la primera evaluación parcial según el cronograma de actividades académicas, y una semana antes de la finalización del semestre. El estudiante puede solicitar reuniones adicionales según sus necesidades."
            },
            {
                "id": 223, "categoria": "TUTORIA",
                "preguntas": ["que hace el tutor con el estudiante", "funciones tutor academico",
                              "expediente tutorado", "seguimiento tutor"],
                "respuesta": "El tutor debe elaborar un expediente del tutorado que incluya el diagnóstico inicial del estudiante, la implementación de estrategias de atención tutorial, la verificación de la mejora del rendimiento académico y la sistematización de los resultados semestrales alcanzados."
            },
            {
                "id": 224, "categoria": "TUTORIA",
                "preguntas": ["tutor cuando falto a clases", "inasistencia clases tutor",
                              "ausencia alumno tutoria"],
                "respuesta": "El tutor solicita información a los docentes sobre aquellos estudiantes que no asistan habitualmente a clase. Luego contacta inmediatamente con ellos para conocer las razones de las ausencias y tomar medidas para que no se repitan."
            },
            {
                "id": 225, "categoria": "TUTORIA",
                "preguntas": ["tutoria primer semestre", "apoyo ingresantes tutoria",
                              "adaptacion universitaria tutoria", "primer año tutoria"],
                "respuesta": "En el primer semestre académico de Estudios Generales, el Tutor Académico dedica especial atención a facilitar la transición y adaptación de los estudiantes a la enseñanza universitaria, orientándolos en metodología de estudio y organización del tiempo."
            },
            {
                "id": 226, "categoria": "TUTORIA",
                "preguntas": ["informacion que maneja el tutor", "registro tutor alumno",
                              "plataforma tutoria", "valoracion tutor"],
                "respuesta": "El tutor cuida el seguimiento de cada tutorado haciendo constar el cumplimiento de visitas y reuniones, los problemas específicos planteados y cualquier circunstancia relevante. La plataforma informática de apoyo recoge también una valoración global al final de curso."
            },
            # ── TUTORÍA — DIMENSIONES ───────────────────────────────
            {
                "id": 230, "categoria": "TUTORIA",
                "preguntas": ["dimensiones de la tutoria", "tipos de tutoria",
                              "areas de la tutoria academica"],
                "respuesta": "La tutoría se cumple en tres dimensiones: académica, personal y profesional. Estas dimensiones buscan ampliar el desarrollo integral del estudiante durante toda su formación universitaria en la UNSAAC."
            },
            {
                "id": 231, "categoria": "TUTORIA",
                "preguntas": ["dimension academica tutoria", "tutoria en lo academico",
                              "apoyo estudios tutoria", "habitos estudio tutoria"],
                "respuesta": "La dimensión académica busca que el estudiante conozca las exigencias de las opciones académicas, aprenda habilidades de estudio eficaces, fomente el pensamiento crítico, identifique sus estilos de aprendizaje individuales y promueva habilidades de toma de decisiones."
            },
            {
                "id": 232, "categoria": "TUTORIA",
                "preguntas": ["dimension personal tutoria", "tutoria desarrollo personal",
                              "autoconocimiento tutoria", "habilidades blandas tutoria"],
                "respuesta": "La dimensión personal fomenta el conocimiento y aceptación de sí mismo, desarrolla el sentido de responsabilidad personal, promueve habilidades interpersonales y de comunicación eficaces, el trabajo en grupo y el respeto hacia los demás."
            },
            {
                "id": 233, "categoria": "TUTORIA",
                "preguntas": ["dimension profesional tutoria", "tutoria orientacion profesional",
                              "futuro laboral tutoria", "carrera profesional tutoria"],
                "respuesta": "La dimensión profesional busca que el estudiante conozca sus propias características, intereses, aptitudes y habilidades. Fomenta el respeto por la diversidad del mundo laboral, comprende la relación entre rendimiento académico y futuro profesional, y desarrolla una actitud positiva hacia el trabajo."
            },
            # ── TUTORÍA — ORGANIZACIÓN ──────────────────────────────
            {
                "id": 240, "categoria": "TUTORIA",
                "preguntas": ["organizacion tutoria escuela", "estructura tutoria unsaac",
                              "comite tutorial escuela", "como se organiza la tutoria"],
                "respuesta": "Cada Escuela Profesional de pregrado organiza el sistema tutorial mediante el Comité Tutorial de Escuela y los tutores. El Comité está integrado por el Decano, el Director de Escuela Profesional y un docente elegido por Consejo de Facultad."
            },
            {
                "id": 241, "categoria": "TUTORIA",
                "preguntas": ["que es el comite tutorial", "funciones comite tutorial",
                              "comite de tutoria escuela profesional"],
                "respuesta": "El Comité Tutorial de la Escuela Profesional es el órgano encargado del adecuado y eficaz funcionamiento de la actividad tutorial. Organiza la actividad, propone tutores, administra la información tutorial y evalúa recomendaciones para casos individuales que requieran atención especial."
            },
            {
                "id": 242, "categoria": "TUTORIA",
                "preguntas": ["director escuela y tutoria", "rol director escuela tutoria",
                              "funciones director en tutoria"],
                "respuesta": "El Director de Escuela Profesional articula el trabajo de los tutores con el Comité Tutorial. Recibe los informes semestrales de los tutores y gestiona las solicitudes de cambio de tutor ante el Comité Tutorial."
            },
            {
                "id": 243, "categoria": "TUTORIA",
                "preguntas": ["quien supervisa la tutoria", "supervision tutoria vicerrectorado",
                              "control programa tutoria"],
                "respuesta": "La actividad tutorial es objeto de supervisión por el Vicerrectorado Académico, el que solicita informes y emite directivas e indicaciones que considere necesarias para el buen funcionamiento del programa de tutorías."
            },
            {
                "id": 244, "categoria": "TUTORIA",
                "preguntas": ["evaluacion programa tutoria", "como se evalua la tutoria",
                              "indicadores tutoria", "resultados tutoria"],
                "respuesta": "Las evaluaciones del programa de tutorías se realizan al finalizar el año académico por el Comité Tutorial de la Escuela Profesional. Se analizan el cumplimiento de objetivos, el impacto en la tasa de deserción y permanencia, y el nivel de satisfacción de estudiantes y docentes."
            },
            # ── BIENESTAR UNIVERSITARIO ─────────────────────────────
            {
                "id": 300, "categoria": "BIENESTAR",
                "preguntas": ["que es bienestar universitario", "servicios bienestar unsaac",
                              "donde ir si tengo problemas personales", "atencion psicologica unsaac"],
                "respuesta": "La Unidad de Bienestar Universitario de la Dirección de Bienestar y Responsabilidad Social de la UNSAAC brinda servicios de atención psicológica, social y de salud a los estudiantes. Los tutores pueden derivar a los estudiantes que requieran atención especializada."
            },
            {
                "id": 301, "categoria": "BIENESTAR",
                "preguntas": ["el tutor puede derivarme a bienestar", "atencion especializada estudiante",
                              "problemas no academicos tutoria", "ayuda psicologica tutoria"],
                "respuesta": "Cuando el docente considera que el estudiante necesita una atención especializada, lo deriva a la Unidad de Bienestar Universitario de la Dirección de Bienestar y Responsabilidad Social de la UNSAAC."
            },
            {
                "id": 302, "categoria": "BIENESTAR",
                "preguntas": ["movilidad estudiantil unsaac", "intercambio estudiantes",
                              "beca movilidad", "estudiar en el extranjero unsaac"],
                "respuesta": "La UNSAAC ofrece programas de movilidad estudiantil que permiten a los estudiantes realizar intercambios académicos en universidades nacionales e internacionales. Para más información debes acercarte a la Dirección de Relaciones Internacionales de la UNSAAC."
            },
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
