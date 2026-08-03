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
        "tan", "te", "tu", "tus", "un", "una", "unas", "unos", "y", "ya", "yo",
        # Pronombres interrogativos: aparecen en casi todas las preguntas del
        # corpus (es un FAQ) y no aportan nada para distinguir la intencion
        # del usuario, pero en frases cortas pueden "ganar" un match por
        # coincidir con esa sola palabra. "como"/"cual"/"cuales" ya estaban
        # arriba; faltaban estos:
        "donde", "cuando", "cuantos", "cuantas", "cuanto", "cuanta", "quien", "quienes", "que"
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
                              "semestres ingenieria informatica", "total de creditos",
                              "creditos totales de la carrera", "cuantos creditos son en total",
                              "cuantos creditos en total tiene informatica",
                              "cuantos creditos tiene la escuela de informatica",
                              "cuantos creditos tiene la escuela profesional"],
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
            {
                "id": 104, "categoria": "MATRICULA",
                "preguntas": ["cuantos creditos puedo llevar", "maximo de creditos por semestre",
                              "limite de creditos matricula", "creditos adicionales tercio superior"],
                "respuesta": "Un estudiante regular puede matricularse en un máximo de 22 créditos por semestre. Los estudiantes de tercio superior pueden solicitar créditos adicionales, previa autorización de la Dirección de Escuela."
            },
            {
                "id": 105, "categoria": "ACADEMICO",
                "preguntas": ["que son los estudios generales", "cuantos creditos de generales son",
                              "estudios generales informatica", "primeros semestres generales"],
                "respuesta": "Los Estudios Generales son los cursos básicos de los dos primeros semestres de la carrera. Debes completar 37 créditos en esta área antes de pasar plenamente a los cursos específicos de la especialidad."
            },
            {
                "id": 106, "categoria": "ACADEMICO",
                "preguntas": ["cuales son los cursos mas dificiles", "que es calculo 1",
                              "que es algoritmos 1", "cursos filtro informatica", "cursos con mas jalados"],
                "respuesta": "Históricamente, cursos como Cálculo I, Algoritmos I y Arquitectura de Computadores requieren mayor dedicación. Se recomienda asistir a las tutorías específicas para estos cursos y coordinar con tu tutor académico si tienes dificultades."
            },
            {
                "id": 107, "categoria": "PRACTICAS",
                "preguntas": ["cuantas horas de practica son", "duracion de las practicas",
                              "horas minimas practicas preprofesionales"],
                "respuesta": "Debes completar un mínimo de 480 horas de prácticas pre-profesionales en una empresa o institución vinculada a la ingeniería informática, debidamente certificadas."
            },
            {
                "id": 108, "categoria": "PRACTICAS",
                "preguntas": ["como inscribo mis practicas", "documentos para practicas",
                              "carta de aceptacion practicas", "que necesito para inscribir practicas"],
                "respuesta": "Para inscribir tus prácticas debes presentar: 1) Carta de Aceptación de la empresa, 2) el Plan de Prácticas, y 3) una Solicitud dirigida al Director de Escuela para la emisión de la Resolución correspondiente."
            },
            {
                "id": 109, "categoria": "EGRESO",
                "preguntas": ["como obtengo el grado de bachiller", "requisitos para bachiller",
                              "grado academico bachiller informatica", "que necesito para egresar",
                              "cuantos creditos necesito para egresar", "creditos para egresar",
                              "cuantos creditos para terminar la carrera"],
                "respuesta": "Para obtener el grado de Bachiller debes haber aprobado los 220 créditos del plan de estudios, acreditar el conocimiento de un idioma extranjero (Nivel B1) y aprobar un curso de herramientas informáticas avanzado."
            },
            {
                "id": 110, "categoria": "ACADEMICO",
                "preguntas": ["cursos del primer semestre", "que llevo en segundo semestre",
                              "malla curricular por semestre", "cursos principales por ciclo"],
                "respuesta": "Carga académica referencial de los primeros semestres:\n1er semestre: Introducción a la Computación, Cálculo I, Comunicación (22 créditos)\n2do semestre: Algoritmos I, Física I, Matemática Discreta I (22 créditos)\n3er semestre: Algoritmos II, Cálculo II, Estadística (21 créditos)\n4to semestre: Estructuras de Datos, Base de Datos I, Física II (22 créditos)"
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
            {
                "id": 245, "categoria": "TUTORIA",
                "preguntas": ["hay tutorias virtuales", "tutoria online", "tutoria por videollamada",
                              "modalidad de la tutoria presencial o virtual"],
                "respuesta": "El Reglamento de Tutoría (CU-0220-2017-UNSAAC) no establece una modalidad virtual específica; la tutoría se desarrolla mediante entrevistas programadas, generalmente presenciales. Sin embargo, algunos tutores pueden ofrecer atención por videollamada según su disponibilidad — coordina directamente con tu tutor asignado para confirmar la modalidad."
            },
            # ── INFRAESTRUCTURA Y SERVICIOS ─────────────────────────
            {
                "id": 400, "categoria": "INFRAESTRUCTURA",
                "preguntas": ["donde estan los laboratorios", "horario de laboratorios de informatica",
                              "laboratorios de computo unsaac"],
                "respuesta": "Los laboratorios de la Escuela de Ingeniería Informática y de Sistemas están en el Pabellón de Informática. El horario de acceso libre suele ser de 8:00 AM a 8:00 PM, sujeto a disponibilidad por clases programadas."
            },
            {
                "id": 401, "categoria": "INFRAESTRUCTURA",
                "preguntas": ["hay libros de ia en la biblioteca", "biblioteca de informatica",
                              "biblioteca virtual unsaac", "bibliografia bases de datos"],
                "respuesta": "Sí, la biblioteca especializada cuenta con bibliografía actualizada sobre IA, bases de datos y desarrollo de software. También tienes acceso a la biblioteca virtual de la UNSAAC (bases de datos como EBSCO y Scopus)."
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
            {
                "id": 303, "categoria": "BIENESTAR",
                "preguntas": ["como postulo beca comedor", "requisitos beca comedor",
                              "comedor universitario unsaac", "beneficio alimentario estudiantes"],
                "respuesta": "La beca comedor es un beneficio gestionado por la Unidad de Bienestar Universitario de la UNSAAC. Los requisitos y el cronograma de postulación se publican cada semestre en el portal de Bienestar y Responsabilidad Social; te recomendamos consultar ahí o acercarte directamente a esa unidad para conocer las fechas y documentos vigentes."
            },
            {
                "id": 500, "categoria": "INSTITUCIONAL",
                "preguntas": ["cuantas carreras tiene la unsaac", "cuantas facultades tiene la unsaac",
                              "que carreras hay en la unsaac"],
                "respuesta": "SIRACTU está especializado en la Escuela Profesional de Ingeniería Informática y de Sistemas, así que no tengo el detalle exacto de todas las carreras y facultades de la UNSAAC. Para esa información institucional general, consulta el portal oficial www.unsaac.edu.pe o la Oficina de Admisión."
            },
            # ── TUTORÍA — PUNTOS ADICIONALES DEL REGLAMENTO ─────────
            {
                "id": 246, "categoria": "TUTORIA",
                "preguntas": ["tutor y estudiantes con discapacidad", "apoyo tutoria discapacidad",
                              "necesidades educativas especiales tutoria", "tutor atiende discapacidad"],
                "respuesta": "El Reglamento de Tutoría (Art. 5.ñ y 13.6) establece que el tutor debe atender a las especificidades de los estudiantes con discapacidad o necesidades educativas especiales, y derivarlos a instancias especializadas cuando su rendimiento se vea afectado por estas causas."
            },
            {
                "id": 247, "categoria": "TUTORIA",
                "preguntas": ["el tutor le avisa a mis padres", "tutor informa a mis padres",
                              "confidencialidad con mis padres tutoria", "tutor contacta a mi familia"],
                "respuesta": "Solo en casos excepcionales y de circunstancia grave (personal o académica), el Tutor Académico puede informar a los padres o representantes legales, de acuerdo con el Comité Tutorial de la Escuela (Art. 13.8). Se procura siempre que sea el propio estudiante quien tome la iniciativa."
            },
            {
                "id": 248, "categoria": "TUTORIA",
                "preguntas": ["cuantas veces puedo cambiar de tutor", "limite de cambios de tutor",
                              "puedo cambiar de tutor mas de una vez"],
                "respuesta": "El reglamento no establece un límite de veces para solicitar el cambio de tutor, siempre que la solicitud esté razonada. Cada solicitud se resuelve individualmente por el Comité Tutorial de la Escuela, y en última instancia por el Vicerrectorado Académico."
            },
            {
                "id": 249, "categoria": "TUTORIA",
                "preguntas": ["quien nombra a los tutores", "como se designa un tutor",
                              "resolucion de nombramiento tutor"],
                "respuesta": "El Comité Tutorial de la Escuela Profesional propone a los tutores, quienes son nombrados mediante Resolución de Decanato (Art. 9° del Reglamento de Tutoría)."
            },
            {
                "id": 250, "categoria": "TUTORIA",
                "preguntas": ["docentes becarios pueden ser tutores", "quien mas puede ser tutor aparte del docente",
                              "colaboradores como tutores"],
                "respuesta": "Cuando el número de estudiantes lo requiere, se puede recurrir a docentes becarios u otros colaboradores del departamento académico para labores de tutoría, siempre bajo la supervisión de un profesor ordinario (Art. 14.2)."
            },
            {
                "id": 251, "categoria": "TUTORIA",
                "preguntas": ["hay capacitacion para los tutores", "los docentes reciben formacion en tutoria",
                              "capacitacion tutoria unsaac"],
                "respuesta": "Sí, el Vicerrectorado Académico, a través de la Dirección de Registro y Servicios Académicos y la Dirección de Calidad y Acreditación, impulsa actividades de capacitación en materia de tutoría universitaria dirigidas a los docentes ordinarios de la UNSAAC."
            },
            # ── ACADÉMICO — VIDA ACADÉMICA DIARIA ───────────────────
            {
                "id": 111, "categoria": "ACADEMICO",
                "preguntas": ["que es el silabo de un curso", "donde veo el silabo",
                              "contenido de un curso silabo"],
                "respuesta": "El sílabo es el documento oficial de cada curso donde el docente detalla los temas, la metodología, el sistema de evaluación y la bibliografía. Normalmente se entrega al inicio del semestre y también puede solicitarse al docente del curso o a la Dirección de Escuela."
            },
            {
                "id": 112, "categoria": "ACADEMICO",
                "preguntas": ["como reviso mi horario de clases", "donde veo mi horario",
                              "consultar horario matricula"],
                "respuesta": "Tu horario de clases se consulta en el sistema de matrícula/intranet de la UNSAAC con tu usuario y contraseña de estudiante. Si tienes problemas de acceso, consulta con la Secretaría de tu Escuela Profesional."
            },
            {
                "id": 113, "categoria": "ACADEMICO",
                "preguntas": ["como veo mis notas", "donde consulto mis calificaciones",
                              "registro de notas unsaac"],
                "respuesta": "Las notas se publican en el sistema académico/intranet de la UNSAAC, en la sección de registro de calificaciones. Si una nota no aparece o crees que está mal registrada, coordina directamente con el docente del curso dentro del plazo que fija el calendario académico."
            },
            {
                "id": 114, "categoria": "ACADEMICO",
                "preguntas": ["como saco mi kardex academico", "donde pido mi kardex",
                              "historial de notas kardex"],
                "respuesta": "El kardex académico (historial completo de cursos y notas) se solicita en la Oficina de Registro y Servicios Académicos o en la Secretaría de tu Escuela Profesional, generalmente mediante una solicitud simple o a través del sistema virtual de trámites."
            },
            {
                "id": 115, "categoria": "ACADEMICO",
                "preguntas": ["que es el tercio superior", "que es el quinto superior",
                              "como subo de tercio superior", "promedio ponderado tercio superior"],
                "respuesta": "El tercio superior agrupa al 33% de estudiantes con mejor promedio ponderado acumulado de su promoción, y el quinto superior al 20% mejor ubicado. Pertenecer a estos grupos suele dar beneficios como créditos adicionales de matrícula o prioridad en algunos trámites. Tu ubicación se actualiza según tu rendimiento cada semestre; confirma el cálculo exacto con la Dirección de Escuela."
            },
            {
                "id": 116, "categoria": "ACADEMICO",
                "preguntas": ["que son los cursos prerequisito", "prelacion de cursos",
                              "puedo llevar un curso sin su prerequisito"],
                "respuesta": "Los prerequisitos son los cursos que debes aprobar antes de poder matricularte en otro curso de la malla (por ejemplo, aprobar Algoritmos I antes de Algoritmos II). El sistema de matrícula no te permite inscribirte en un curso si no cumples su prerequisito; revisa la malla curricular vigente en tu Escuela Profesional."
            },
            {
                "id": 117, "categoria": "ACADEMICO",
                "preguntas": ["que son los cursos electivos", "diferencia curso obligatorio y electivo",
                              "como me inscribo a un electivo"],
                "respuesta": "Los cursos electivos son asignaturas optativas dentro de tu malla que te permiten profundizar en un área de tu interés (por ejemplo, dentro de una especialidad). Se matriculan igual que los demás cursos, sujetos a la oferta que publique la Escuela cada semestre y al cupo disponible."
            },
            # ── TRÁMITES ACADÉMICOS ──────────────────────────────────
            {
                "id": 600, "categoria": "TRAMITE",
                "preguntas": ["como hago una reserva de matricula", "requisitos reserva de matricula",
                              "puedo congelar mi matricula", "reserva de vacante unsaac"],
                "respuesta": "La reserva de matrícula te permite suspender temporalmente tus estudios sin perder tu vacante. Se tramita presentando una solicitud a la Dirección de Escuela Profesional, normalmente antes del inicio o dentro de los primeros días del semestre. Los plazos y el número máximo de semestres que puedes reservar los fija el reglamento general de estudios vigente; confírmalos en Secretaría Académica."
            },
            {
                "id": 601, "categoria": "TRAMITE",
                "preguntas": ["como hago un retiro de curso", "puedo retirarme de un curso",
                              "retiro de semestre completo", "hasta cuando puedo retirar un curso"],
                "respuesta": "El retiro de curso o de semestre se solicita mediante un trámite en Secretaría Académica de tu Escuela, dentro del plazo que establece el calendario académico de cada semestre (usualmente antes de la evaluación parcial). Pasado ese plazo, normalmente ya no procede el retiro. Verifica la fecha límite vigente en tu Escuela."
            },
            {
                "id": 602, "categoria": "TRAMITE",
                "preguntas": ["que es el examen de aplazados", "examen de subsanacion",
                              "puedo dar examen de rezagados"],
                "respuesta": "El examen de aplazados (o subsanación) es una evaluación adicional para estudiantes que no aprobaron un curso en el ciclo regular, sujeta a las condiciones que fije el reglamento de estudios y el calendario académico de tu Escuela. No todos los cursos ni todas las notas son necesariamente subsanables; consulta con tu Escuela Profesional los cursos y fechas habilitadas cada semestre."
            },
            {
                "id": 603, "categoria": "TRAMITE",
                "preguntas": ["mi nota esta mal registrada", "como pido rectificacion de nota",
                              "error en mi calificacion"],
                "respuesta": "Si detectas un error en tu nota, comunícalo primero directamente al docente del curso dentro del plazo fijado por el calendario académico. Si no se resuelve, puedes presentar una solicitud formal de rectificación de nota en la Secretaría de tu Escuela Profesional."
            },
            {
                "id": 604, "categoria": "TRAMITE",
                "preguntas": ["como pido una constancia de estudios", "constancia de matricula unsaac",
                              "necesito una constancia para una beca externa"],
                "respuesta": "La constancia de estudios o de matrícula se solicita en la Oficina de Registro y Servicios Académicos o mediante el sistema virtual de trámites (mesa de partes) de la UNSAAC, indicando el motivo de la solicitud."
            },
            {
                "id": 605, "categoria": "TRAMITE",
                "preguntas": ["como pido un certificado de estudios", "certificado de notas oficial"],
                "respuesta": "El certificado de estudios (documento oficial con tus notas y cursos aprobados) se tramita en la Oficina de Registro y Servicios Académicos de la UNSAAC, generalmente previo pago de una tasa administrativa."
            },
            {
                "id": 606, "categoria": "TRAMITE",
                "preguntas": ["perdi mi carne universitario", "duplicado de carne unsaac",
                              "como saco mi carne de estudiante"],
                "respuesta": "El duplicado o la emisión de tu carné universitario se tramita en la Oficina de Bienestar Universitario o Registro Académico, presentando una solicitud y, en caso de pérdida, normalmente una declaración jurada."
            },
            {
                "id": 607, "categoria": "TRAMITE",
                "preguntas": ["como hago un traslado interno", "cambio de escuela profesional unsaac",
                              "quiero cambiarme de carrera dentro de la unsaac"],
                "respuesta": "El traslado interno (cambio de una Escuela Profesional a otra dentro de la UNSAAC) se solicita en periodos específicos fijados por la universidad, cumpliendo requisitos como rendimiento académico mínimo y vacantes disponibles. Consulta las convocatorias vigentes en la Dirección de Registro y Servicios Académicos."
            },
            {
                "id": 608, "categoria": "TRAMITE",
                "preguntas": ["como hago un traslado externo", "vengo de otra universidad quiero trasladarme",
                              "traslado externo a la unsaac"],
                "respuesta": "El traslado externo (ingreso desde otra universidad) se rige por convocatorias específicas de la UNSAAC, con requisitos de rendimiento académico y vacantes limitadas por Escuela Profesional. La información y el cronograma se publican en el portal de Admisión."
            },
            {
                "id": 609, "categoria": "TRAMITE",
                "preguntas": ["como convalido cursos de otra universidad", "convalidacion de cursos unsaac",
                              "me reconocen cursos aprobados en otra universidad"],
                "respuesta": "La convalidación de cursos se solicita en la Dirección de Escuela Profesional, adjuntando sílabos y certificados de la universidad de origen. Una comisión académica evalúa la equivalencia de contenidos y créditos antes de aprobar la convalidación."
            },
            {
                "id": 610, "categoria": "TRAMITE",
                "preguntas": ["como saco mi constancia de tercio superior", "certificado de quinto superior"],
                "respuesta": "La constancia de tercio o quinto superior se solicita en la Secretaría de tu Escuela Profesional u Oficina de Registro Académico, que certifica tu ubicación según tu promedio ponderado acumulado."
            },
            {
                "id": 611, "categoria": "TRAMITE",
                "preguntas": ["como hago un reclamo formal", "libro de reclamaciones unsaac",
                              "quiero quejarme de un tramite"],
                "respuesta": "Puedes presentar tu reclamo a través del Libro de Reclamaciones (físico o virtual) de la UNSAAC, o mediante una solicitud dirigida a la Dirección de Escuela Profesional u oficina correspondiente, detallando el trámite o situación específica."
            },
            # ── MATRÍCULA ────────────────────────────────────────────
            {
                "id": 700, "categoria": "MATRICULA",
                "preguntas": ["que necesito para matricularme", "requisitos de matricula cada semestre",
                              "documentos para matricularme"],
                "respuesta": "Para matricularte cada semestre generalmente necesitas no tener deudas pendientes con la universidad, haber pagado la tasa de matrícula (si aplica) y realizar el proceso dentro del sistema virtual en las fechas del calendario académico. Verifica los requisitos exactos y vigentes en tu Escuela Profesional."
            },
            {
                "id": 701, "categoria": "MATRICULA",
                "preguntas": ["que es la matricula extemporanea", "puedo matricularme fuera de fecha",
                              "matricula tardia unsaac"],
                "respuesta": "La matrícula extemporánea es un periodo adicional, posterior a la matrícula regular, para estudiantes que no pudieron matricularse en las fechas normales, sujeto a un cronograma y condiciones específicas que fija cada semestre la universidad."
            },
            {
                "id": 702, "categoria": "MATRICULA",
                "preguntas": ["que significa tener matricula condicionada", "consecuencias de matricula condicionada",
                              "por que estoy en matricula condicionada"],
                "respuesta": "La matrícula condicionada suele aplicarse a estudiantes con bajo rendimiento académico (por ejemplo, cursos desaprobados repetidamente). Implica restricciones como un menor número de créditos permitidos y la asignación obligatoria de un tutor académico. Las condiciones exactas las define el reglamento de estudios de tu Escuela."
            },
            {
                "id": 703, "categoria": "MATRICULA",
                "preguntas": ["cuantos creditos minimos debo llevar", "matricula minima de creditos"],
                "respuesta": "Existe un número mínimo de créditos exigido para mantener la condición de estudiante regular, que puede variar según el reglamento vigente. Consulta con la Secretaría de tu Escuela Profesional el mínimo aplicable a tu situación."
            },
            # ── GRADOS Y TÍTULOS ─────────────────────────────────────
            {
                "id": 800, "categoria": "TITULACION",
                "preguntas": ["diferencia entre bachiller y titulo profesional", "que es primero bachiller o titulo",
                              "bachiller y titulacion son lo mismo"],
                "respuesta": "El Bachillerato es el primer grado académico que obtienes al completar tus créditos, el idioma extranjero y los requisitos generales. El Título Profesional es un paso posterior, independiente, que te habilita a ejercer la profesión y que requiere cumplir una modalidad de titulación adicional (tesis, suficiencia profesional u otra que fije tu Escuela)."
            },
            {
                "id": 801, "categoria": "TITULACION",
                "preguntas": ["cuales son las modalidades de titulacion", "como me puedo titular",
                              "formas de obtener el titulo profesional"],
                "respuesta": "Las modalidades de titulación más comunes incluyen la sustentación de tesis, el examen de suficiencia profesional y, en algunos casos, cursos de titulación o trabajos de suficiencia. Las modalidades vigentes y sus requisitos específicos los define el reglamento de grados y títulos de tu Escuela Profesional."
            },
            {
                "id": 802, "categoria": "TITULACION",
                "preguntas": ["requisitos para sustentar tesis", "como inscribo mi proyecto de tesis",
                              "pasos para hacer tesis"],
                "respuesta": "Para sustentar tesis generalmente debes: tener el grado de Bachiller, presentar y aprobar un proyecto de tesis ante la Escuela, contar con un asesor designado, y finalmente sustentar ante un jurado. Los plazos y formatos exactos los define el reglamento de grados y títulos vigente; consúltalo en tu Escuela Profesional."
            },
            {
                "id": 803, "categoria": "TITULACION",
                "preguntas": ["tengo un plazo para titularme despues del bachillerato", "vence mi bachillerato",
                              "hasta cuando puedo titularme"],
                "respuesta": "Los plazos para titularte después de obtener el Bachillerato dependen del reglamento de grados y títulos vigente al momento de tu egreso. Te recomendamos confirmar directamente en la Dirección de Escuela si existe algún plazo o condición aplicable a tu promoción."
            },
            # ── BIENESTAR — SERVICIOS ADICIONALES ───────────────────
            {
                "id": 900, "categoria": "BIENESTAR",
                "preguntas": ["tengo seguro estudiantil", "seguro medico unsaac",
                              "que cubre el seguro de estudiante"],
                "respuesta": "La UNSAAC brinda a sus estudiantes regulares acceso a un seguro/tópico de salud básico a través de la Unidad de Bienestar Universitario. Para conocer la cobertura exacta y cómo activarlo, acércate directamente a esa unidad."
            },
            {
                "id": 901, "categoria": "BIENESTAR",
                "preguntas": ["hay topico de salud en la universidad", "atencion medica campus unsaac",
                              "enfermeria universidad"],
                "respuesta": "La UNSAAC cuenta con un tópico de salud para atención médica básica dentro del campus, a cargo de la Unidad de Bienestar Universitario. Para casos de mayor complejidad te derivan al centro de salud correspondiente."
            },
            {
                "id": 902, "categoria": "BIENESTAR",
                "preguntas": ["hay actividades deportivas en la unsaac", "selecciones deportivas universitarias",
                              "como me inscribo a un equipo deportivo"],
                "respuesta": "La UNSAAC promueve actividades deportivas y selecciones representativas gestionadas por la Unidad de Bienestar Universitario / Oficina de Deportes. Puedes acercarte a esa unidad para conocer las disciplinas activas y el proceso de inscripción."
            },
            {
                "id": 903, "categoria": "BIENESTAR",
                "preguntas": ["que es el centro federado", "como participo en la representacion estudiantil",
                              "asociacion de estudiantes de informatica"],
                "respuesta": "El Centro Federado (o asociación de estudiantes) de tu Escuela Profesional es el órgano de representación estudiantil ante las autoridades académicas. Sus representantes se eligen periódicamente; consulta con tus compañeros o la Dirección de Escuela para conocer al centro federado vigente y cómo participar."
            },
            {
                "id": 904, "categoria": "BIENESTAR",
                "preguntas": ["horario del comedor universitario", "donde queda el comedor universitario"],
                "respuesta": "El comedor universitario, administrado por Bienestar Universitario, atiende con un horario fijado cada semestre. Confirma el horario y ubicación vigentes directamente en esa unidad, especialmente si tienes la beca comedor."
            },
            {
                "id": 905, "categoria": "BIENESTAR",
                "preguntas": ["hay residencia universitaria", "albergue estudiantil unsaac",
                              "vivienda para estudiantes de provincia"],
                "respuesta": "Algunas universidades públicas cuentan con residencia o albergue estudiantil gestionado por Bienestar Universitario, generalmente con cupos limitados para estudiantes de bajos recursos o de provincia. Consulta directamente en esa unidad si la UNSAAC cuenta con este servicio y sus requisitos vigentes."
            },
            {
                "id": 906, "categoria": "BIENESTAR",
                "preguntas": ["hay becas de excelencia academica", "como postulo a una beca de estudios",
                              "becas aparte de la beca comedor"],
                "respuesta": "Además de la beca comedor, Bienestar Universitario suele gestionar otros beneficios como becas de estudio o apoyo económico para estudiantes de bajos recursos con buen rendimiento académico. Los requisitos y el cronograma de postulación se publican cada semestre en esa unidad."
            },
            {
                "id": 907, "categoria": "BIENESTAR",
                "preguntas": ["como denuncio hostigamiento sexual", "acoso en la universidad a donde reporto",
                              "oficina contra el hostigamiento sexual unsaac"],
                "respuesta": "Por la Ley Universitaria 30220, la UNSAAC debe contar con una instancia especializada para prevenir e investigar casos de hostigamiento sexual. Si necesitas reportar un caso, acude directamente a esa oficina o a la Defensoría Universitaria; el tutor también puede orientarte y derivarte de forma confidencial."
            },
            # ── CONTACTO E INFRAESTRUCTURA ───────────────────────────
            {
                "id": 1000, "categoria": "CONTACTO",
                "preguntas": ["horario de atencion de secretaria de escuela", "cuando atiende la secretaria academica",
                              "horario de la direccion de escuela"],
                "respuesta": "El horario de atención de la Secretaría de la Escuela Profesional de Ingeniería Informática y de Sistemas suele ser en horario de oficina (mañana y tarde) en días hábiles. Te recomendamos confirmar el horario vigente llamando o visitando la Dirección de Escuela, ya que puede variar por temporada."
            },
            {
                "id": 1001, "categoria": "CONTACTO",
                "preguntas": ["telefono de la escuela de informatica", "correo de la direccion de escuela",
                              "como contacto a la escuela profesional"],
                "respuesta": "Para el teléfono y correo oficial vigente de la Escuela Profesional de Ingeniería Informática y de Sistemas, consulta el portal institucional www.unsaac.edu.pe o acércate presencialmente a la Dirección de Escuela, ya que estos datos de contacto pueden actualizarse."
            },
            {
                "id": 1002, "categoria": "CONTACTO",
                "preguntas": ["donde queda la escuela de informatica en el campus", "ubicacion pabellon de informatica"],
                "respuesta": "La Escuela Profesional de Ingeniería Informática y de Sistemas funciona en el Pabellón de Informática de la Ciudad Universitaria de la UNSAAC (Cusco). Si es tu primera vez, puedes pedir orientación en el ingreso principal del campus."
            },
            {
                "id": 1003, "categoria": "CONTACTO",
                "preguntas": ["como contacto al director de escuela", "quiero hablar con el director de escuela"],
                "respuesta": "Puedes solicitar una cita con el Director de la Escuela Profesional acercándote a la Secretaría de Escuela o mediante el correo institucional que publica la Escuela. Para temas de tutoría, primero coordina con tu tutor asignado antes de escalar al Director."
            },
            {
                "id": 1200, "categoria": "SERVICIOS_TIC",
                "preguntas": ["como activo mi correo institucional", "correo unsaac estudiante",
                              "no puedo entrar a mi correo de la universidad"],
                "respuesta": "El correo institucional se activa generalmente al matricularte por primera vez; el usuario suele basarse en tu código universitario. Si no puedes acceder, consulta con la Oficina de Informática/Sistemas de la UNSAAC para recuperar o activar tu cuenta."
            },
            {
                "id": 1201, "categoria": "SERVICIOS_TIC",
                "preguntas": ["como entro al aula virtual", "no puedo acceder al campus virtual",
                              "plataforma virtual de clases unsaac"],
                "respuesta": "El aula o campus virtual se accede con tu usuario y contraseña de estudiante desde el portal de la UNSAAC. Si tienes problemas de acceso, contacta a la Oficina de Informática/Sistemas o al docente del curso para verificar tu matrícula."
            },
            {
                "id": 1202, "categoria": "SERVICIOS_TIC",
                "preguntas": ["problemas con la plataforma de matricula online", "no puedo matricularme por internet",
                              "error en el sistema de matricula"],
                "respuesta": "Si tienes problemas técnicos con el sistema de matrícula en línea, repórtalos de inmediato a la Oficina de Registro y Servicios Académicos o a Informática/Sistemas, ya que la matrícula suele tener fechas límite estrictas."
            },
            {
                "id": 1203, "categoria": "SERVICIOS_TIC",
                "preguntas": ["hay wifi en el campus", "internet gratis en la universidad"],
                "respuesta": "La UNSAAC suele contar con red WiFi institucional en algunas zonas del campus (biblioteca, pabellones). La disponibilidad y el proceso de conexión los puedes confirmar con la Oficina de Informática/Sistemas."
            },
            {
                "id": 1204, "categoria": "SERVICIOS_TIC",
                "preguntas": ["puedo llevarme libros de la biblioteca a mi casa", "prestamo a domicilio biblioteca"],
                "respuesta": "El préstamo de libros a domicilio en la biblioteca especializada suele estar sujeto a un reglamento propio (plazos, cantidad de libros, tipo de usuario). Consulta las condiciones vigentes directamente en la biblioteca de tu Escuela o la Biblioteca Central de la UNSAAC."
            },
            # ── ADMISIÓN E INVESTIGACIÓN ─────────────────────────────
            {
                "id": 1400, "categoria": "ADMISION",
                "preguntas": ["que modalidades de ingreso hay a la unsaac", "como postulo a la unsaac",
                              "examen de admision unsaac cepru"],
                "respuesta": "La UNSAAC ofrece distintas modalidades de ingreso, entre ellas el examen ordinario, el CEPRU (Centro Preuniversitario) y modalidades especiales (primeros puestos, deportistas calificados, traslados, entre otras). Los requisitos y cronograma vigentes se publican en el portal de la Oficina Central de Admisión."
            },
            {
                "id": 1401, "categoria": "ADMISION",
                "preguntas": ["donde queda la oficina de admision", "contacto oficina de admision unsaac"],
                "respuesta": "La Oficina Central de Admisión de la UNSAAC gestiona todo el proceso de ingreso a la universidad. Para información y contacto actualizado, consulta el portal oficial www.unsaac.edu.pe."
            },
            {
                "id": 1300, "categoria": "INVESTIGACION",
                "preguntas": ["como participo en un semillero de investigacion", "grupos de investigacion informatica",
                              "quiero hacer investigacion como estudiante"],
                "respuesta": "Puedes participar en semilleros o grupos de investigación acercándote a los docentes de tu especialidad de interés (Ingeniería de Software, IA y Visión Artificial, Ciberseguridad y Redes, o Ciencias de la Computación), quienes suelen liderar proyectos y líneas de investigación dentro de la Escuela."
            },
            {
                "id": 1301, "categoria": "INVESTIGACION",
                "preguntas": ["hay concursos de programacion en la unsaac", "competencias estudiantiles de informatica",
                              "hackathon unsaac"],
                "respuesta": "La Escuela y agrupaciones estudiantiles suelen organizar u promover la participación en concursos de programación, hackathones y competencias afines. Consulta con tu Centro Federado o los docentes de tu especialidad sobre las convocatorias vigentes."
            },
            # ── CRONOGRAMA ACADÉMICO ─────────────────────────────────
            {
                "id": 1100, "categoria": "CRONOGRAMA",
                "preguntas": ["cuando empiezan las clases", "fecha de inicio de clases semestre",
                              "calendario academico unsaac"],
                "respuesta": "Las fechas de inicio de clases, matrícula y exámenes se publican cada semestre en el calendario académico oficial de la UNSAAC, disponible en el portal institucional o en tu Escuela Profesional. Las fechas cambian cada semestre, así que verifica siempre la versión vigente."
            },
            {
                "id": 1101, "categoria": "CRONOGRAMA",
                "preguntas": ["cuando son los examenes parciales", "fecha del examen final",
                              "cronograma de evaluaciones"],
                "respuesta": "Las fechas de exámenes parciales y finales las fija el calendario académico de cada semestre y pueden variar por curso según el sílabo. Consulta el cronograma vigente en el portal de la UNSAAC o con el docente de cada curso."
            },
            {
                "id": 1102, "categoria": "CRONOGRAMA",
                "preguntas": ["cuando son las fechas de matricula", "cronograma de matricula semestral"],
                "respuesta": "Las fechas de matrícula regular y extemporánea se publican cada semestre en el calendario académico oficial de la UNSAAC. Revisa el portal institucional cerca del inicio de cada semestre para conocer las fechas exactas."
            },
            {
                "id": 1103, "categoria": "CRONOGRAMA",
                "preguntas": ["hay ciclo de verano en la unsaac", "curso de verano para adelantar creditos",
                              "vacaciones academicas hay clases"],
                "respuesta": "Algunas Escuelas Profesionales ofrecen ciclo de verano (periodo intensivo, generalmente opcional y con costo adicional) para adelantar o recuperar cursos. La disponibilidad y los cursos ofrecidos varían cada año; confirma con tu Escuela si se dictará ciclo de verano y qué cursos incluye."
            },
            # ── REGLAMENTO GENERAL DE ESTUDIOS ──────────────────────
            {
                "id": 1500, "categoria": "REGLAMENTO",
                "preguntas": ["cuales son mis derechos como estudiante", "deberes del estudiante universitario",
                              "derechos y deberes unsaac"],
                "respuesta": "Como estudiante de la UNSAAC tienes derechos como recibir una formación de calidad, ser evaluado con criterios objetivos, tener un tutor asignado y acceder a los servicios de bienestar universitario; y deberes como cumplir el reglamento de estudios, respetar a la comunidad universitaria y mantener un rendimiento académico adecuado. El detalle completo está en el Estatuto y el Reglamento General de Estudios de la UNSAAC."
            },
            {
                "id": 1501, "categoria": "REGLAMENTO",
                "preguntas": ["cual es la nota minima para aprobar un curso", "sistema de calificacion vigesimal",
                              "cuanto es la nota aprobatoria"],
                "respuesta": "En la UNSAAC, como en la mayoría de universidades peruanas, se usa el sistema de calificación vigesimal (0 a 20), donde la nota mínima aprobatoria suele ser 10.5 u 11 según el reglamento de evaluación vigente de tu curso o Escuela. Confirma el criterio exacto en el sílabo del curso."
            },
            {
                "id": 1502, "categoria": "REGLAMENTO",
                "preguntas": ["que pasa si desapruebo el mismo curso varias veces", "riesgo de separacion por bajo rendimiento",
                              "me pueden separar de la universidad por jalar cursos"],
                "respuesta": "Desaprobar repetidamente un mismo curso puede derivar en matrícula condicionada (con tutor obligatorio) y, en casos reglamentados de bajo rendimiento sostenido, hasta en la separación del estudiante, según lo que establezca el Reglamento General de Estudios vigente. Si estás en esta situación, contacta cuanto antes a tu tutor académico o a la Dirección de Escuela para conocer tus opciones."
            },
            {
                "id": 1503, "categoria": "REGLAMENTO",
                "preguntas": ["que es el vicerrectorado academico", "funciones vicerrectorado academico unsaac"],
                "respuesta": "El Vicerrectorado Académico es la autoridad universitaria encargada de supervisar la gestión académica de la UNSAAC, incluyendo la actividad tutorial, y de emitir directivas para el buen funcionamiento de los programas académicos."
            },
            {
                "id": 1504, "categoria": "REGLAMENTO",
                "preguntas": ["que es el consejo de facultad", "funciones del consejo de facultad"],
                "respuesta": "El Consejo de Facultad es el órgano de gobierno de cada Facultad, integrado por el Decano, docentes representantes y estudiantes. Entre sus funciones está la elección del docente que integra el Comité Tutorial de la Escuela Profesional."
            },
            {
                "id": 1505, "categoria": "REGLAMENTO",
                "preguntas": ["que es la oficina de calidad y acreditacion", "direccion de calidad y acreditacion unsaac"],
                "respuesta": "La Dirección de Calidad y Acreditación de la UNSAAC impulsa, junto con el Vicerrectorado Académico, los procesos de mejora continua y acreditación de las Escuelas Profesionales (como la acreditación ICACIT de Ingeniería Informática), incluyendo la capacitación docente en temas como la tutoría."
            },
            # ── TRÁMITES — REQUISITOS DE GRADO ──────────────────────
            {
                "id": 612, "categoria": "TRAMITE",
                "preguntas": ["donde doy el examen de idioma para el bachillerato", "examen de ingles nivel b1 unsaac",
                              "como acredito idioma extranjero para bachiller"],
                "respuesta": "El requisito de idioma extranjero (Nivel B1) para el Bachillerato se acredita generalmente mediante un examen o certificado del Centro de Idiomas de la UNSAAC u otra institución reconocida. Consulta con la Dirección de Escuela o el Centro de Idiomas los requisitos y fechas vigentes."
            },
            # ── MATRÍCULA — CUPOS ────────────────────────────────────
            {
                "id": 704, "categoria": "MATRICULA",
                "preguntas": ["no hay vacantes en el curso que quiero llevar", "curso lleno al matricularme",
                              "que hago si no consigo cupo en un curso"],
                "respuesta": "Si un curso no tiene vacantes disponibles al matricularte, puedes solicitar una ampliación de vacante en Secretaría de Escuela (sujeta a la capacidad del aula y aprobación del docente) o esperar el periodo de matrícula extemporánea, donde a veces se liberan cupos."
            },
            # ── SERVICIOS TIC — CUENTA ───────────────────────────────
            {
                "id": 1205, "categoria": "SERVICIOS_TIC",
                "preguntas": ["como cambio mi contraseña del sistema academico", "olvide mi clave del sistema",
                              "recuperar contraseña intranet unsaac"],
                "respuesta": "Para cambiar o recuperar tu contraseña del sistema académico/intranet, usa la opción de recuperación de clave en el portal de la UNSAAC (usualmente con tu correo institucional) o acude a la Oficina de Informática/Sistemas si el problema persiste."
            },
            # ── ACADÉMICO — EVALUACIÓN DOCENTE Y COMUNICADOS ────────
            {
                "id": 118, "categoria": "ACADEMICO",
                "preguntas": ["como participo en la evaluacion docente", "encuesta de evaluacion a profesores"],
                "respuesta": "La evaluación docente suele realizarse mediante una encuesta en el sistema virtual al final de cada semestre, donde calificas el desempeño de tus profesores. Su resultado es uno de los insumos que usa la universidad para la mejora continua de la calidad educativa."
            },
            {
                "id": 1004, "categoria": "CONTACTO",
                "preguntas": ["como me entero de comunicados de la escuela", "donde veo avisos oficiales de la escuela",
                              "redes sociales de la escuela de informatica"],
                "respuesta": "Los comunicados oficiales de la Escuela Profesional de Ingeniería Informática y de Sistemas suelen publicarse en el portal institucional de la UNSAAC, en murales/paneles físicos de la Escuela y, en algunos casos, en redes sociales oficiales. Consulta directamente con la Secretaría de Escuela cuáles son los canales vigentes."
            },
            {
                "id": 119, "categoria": "ACADEMICO",
                "preguntas": ["que es la resolucion de expedito", "como saco mi resolucion de egresado",
                              "documento de expedito para titularme"],
                "respuesta": "La Resolución de Expedito certifica que has cumplido con todos los créditos y requisitos del plan de estudios (egresado). Se tramita en la Dirección de Escuela Profesional una vez culminado el último semestre, y es el paso previo para iniciar tu proceso de Bachillerato."
            },
        ]

    def _construir_indice(self):
        # Un solo vector por ENTRADA (combinando todas sus variantes de
        # pregunta), no un vector por variante. Con un vector por variante
        # (arquitectura anterior) el indice quedaba lleno de frases muy
        # cortas (2-4 palabras): compartir una sola palabra generica con
        # una de esas frases bastaba para "ganar" el match aunque el tema
        # no tuviera nada que ver. Al combinar las variantes, cada entrada
        # tiene un vector mas rico y estable, y el IDF refleja cuantas
        # ENTRADAS (no frases) usan cada palabra -- calculo mas correcto.
        corpus_tokens = []
        for e in self.base:
            tokens_entrada = []
            for p in e["preguntas"]:
                tokens_entrada.extend(self.nlp.tokenizar(p))
            corpus_tokens.append(tokens_entrada)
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

class TutorLookup:
    """Búsqueda exacta de tutor asignado por código de estudiante.

    Se carga de src/data/tutores.json (generado con
    scripts/generar_tutores_json.py a partir del Excel de distribución de
    tutoría). Ese JSON contiene datos personales reales de estudiantes y no
    se sube al repositorio (ver .gitignore) — si no existe, la búsqueda por
    código simplemente queda deshabilitada.
    """

    # "tuto" es el apócope informal de "tutor" que usan muchos estudiantes
    # al escribir rápido (ej. "mi tuto"); se acepta en todos los patrones.
    _TUTOR = r"tuto[r]?"
    PATRON_CODIGO = re.compile(r"\b" + _TUTOR + r"\b", re.IGNORECASE)
    PATRON_NUMERO = re.compile(r"\b(\d{5,6})\b")
    # Ventana corta a propósito: solo debe disparar con "cuantos tutores"
    # pegados (conteo global), NO cuando hay otro sustantivo en medio como
    # en "cuantos estudiantes puede tener un tutor" (eso es PATRON_CARGA).
    PATRON_CONTEO = re.compile(r"\bcuant[oa]s?\b[^.?!]{0,15}\b" + _TUTOR, re.IGNORECASE)
    # "tutor" es una palabra tan frecuente en el corpus que el TF-IDF le da
    # poco peso (IDF bajo) y esta pregunta puede perder frente a entradas no
    # relacionadas que comparten palabras genéricas como "cuantos"/"tiene".
    # Por eso se resuelve de forma determinística, igual que el código y el
    # conteo de tutores, en vez de dejarla en manos del TF-IDF.
    PATRON_CARGA = re.compile(
        r"\b" + _TUTOR + r"\b[^.?!]{0,30}\b(alumnos|estudiantes|tutorados)\b"
        r"|\b(alumnos|estudiantes|tutorados)\b[^.?!]{0,30}\b" + _TUTOR + r"\b",
        re.IGNORECASE,
    )
    # Intención explícita de identidad ("¿quién es MI tutor?", "cómo se
    # llama mi tuto?") — distinto de preguntas conceptuales genéricas como
    # "qué es un tutor" o "cómo cambio de tutor", que sí deben ir al TF-IDF.
    PATRON_IDENTIDAD = re.compile(
        r"(quien\s+es|como\s+se\s+llama|nombre\s+de|cual\s+es)\s+mi\s+" + _TUTOR + r"\b",
        re.IGNORECASE,
    )

    def __init__(self, ruta_json=None):
        self.tutores = {}
        self.ruta = ruta_json or os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "data", "tutores.json"
        )
        self._cargar()

    def _cargar(self):
        if os.path.exists(self.ruta):
            with open(self.ruta, "r", encoding="utf-8") as f:
                self.tutores = json.load(f)

    def es_consulta_de_tutor(self, consulta):
        return bool(self.PATRON_CODIGO.search(consulta))

    def es_consulta_de_conteo(self, consulta):
        return bool(self.PATRON_CONTEO.search(consulta))

    def es_consulta_de_carga(self, consulta):
        return bool(self.PATRON_CARGA.search(consulta))

    def es_consulta_de_identidad(self, consulta):
        return bool(self.PATRON_IDENTIDAD.search(consulta))

    def extraer_codigo(self, consulta):
        m = self.PATRON_NUMERO.search(consulta)
        return m.group(1) if m else None

    def buscar(self, codigo):
        return self.tutores.get(codigo)

    def contar_tutores(self):
        """Número de docentes-tutores distintos y de estudiantes indexados
        en el semestre vigente (según el Excel de distribución cargado)."""
        docentes = {d["tutor"] for d in self.tutores.values()}
        return len(docentes), len(self.tutores)

class RecordatorioProactivo:
    """Recordatorios de plazos institucionales (matrícula, becas, evaluación
    docente, etc.) que SIRACTU menciona proactivamente al iniciar la
    conversación si están próximos a vencer — sin necesitar un canal de
    envío push (SMS/WhatsApp/email).

    Se cargan de src/data/plazos.json, un archivo público (sin datos
    personales) que el equipo de Bienestar/Escuela debe mantener
    actualizado cada semestre con el calendario académico vigente.
    """

    def __init__(self, ruta_json=None, dias_anticipacion=7):
        self.plazos = []
        self.dias_anticipacion = dias_anticipacion
        self.ruta = ruta_json or os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "data", "plazos.json"
        )
        self._cargar()

    def _cargar(self):
        if os.path.exists(self.ruta):
            with open(self.ruta, "r", encoding="utf-8") as f:
                self.plazos = json.load(f).get("plazos", [])

    def proximos(self, hoy=None):
        """Plazos cuya fecha cae entre hoy y `dias_anticipacion` días después."""
        hoy = hoy or datetime.now().date()
        resultado = []
        for p in self.plazos:
            try:
                fecha = datetime.strptime(p["fecha"], "%Y-%m-%d").date()
            except (ValueError, KeyError):
                continue
            dias_restantes = (fecha - hoy).days
            if 0 <= dias_restantes <= self.dias_anticipacion:
                resultado.append({**p, "dias_restantes": dias_restantes})
        resultado.sort(key=lambda p: p["dias_restantes"])
        return resultado

    def mensaje(self, hoy=None):
        proximos = self.proximos(hoy)
        if not proximos:
            return None
        lineas = ["Antes de continuar, un par de recordatorios importantes:"]
        for p in proximos:
            cuando = "HOY" if p["dias_restantes"] == 0 else f"en {p['dias_restantes']} día(s)"
            lineas.append(f"- {p['nombre']}: {p['descripcion']} (vence {cuando}, {p['fecha']})")
        return "\n".join(lineas)

class SIRACTU_Bot:
    """Clase principal del Chatbot que coordina la interacción."""

    ESCALAMIENTOS_LOG = os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "escalamientos_log.txt"
    )

    def __init__(self):
        self.nlp = NLPProcessor()
        self.kb = KnowledgeBase(self.nlp)
        self.tutores = TutorLookup()
        self.recordatorios = RecordatorioProactivo()
        self.historial = []
        self.session_id = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.ultima_consulta_sin_responder = None

    def escalar_a_tutor(self, consulta, codigo=None):
        """Registra una consulta que el TF-IDF no pudo resolver como un
        ticket para que la revise un tutor humano. Si se da el código del
        estudiante y coincide con la tabla de tutores, el ticket se dirige
        directo a su tutor asignado (ver TutorLookup)."""
        tutor_asignado = None
        if codigo:
            datos = self.tutores.buscar(codigo)
            if datos:
                tutor_asignado = datos["tutor"]

        with open(self.ESCALAMIENTOS_LOG, "a", encoding="utf-8") as f:
            f.write("\n" + "-" * 60 + "\n")
            f.write(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] SESION: {self.session_id}\n")
            f.write(f"CONSULTA          : {consulta}\n")
            f.write(f"CODIGO_ESTUDIANTE : {codigo or 'no proporcionado'}\n")
            f.write(f"TUTOR_ASIGNADO    : {tutor_asignado or 'no identificado'}\n")
            f.write("ESTADO            : PENDIENTE\n")

        self.ultima_consulta_sin_responder = None

        if tutor_asignado:
            return (
                f"Listo, envié tu consulta a tu tutor asignado, {tutor_asignado}, "
                "para que te responda directamente. Si es urgente, también puedes "
                "buscarlo/a en la Escuela."
            )
        return (
            "Listo, registré tu consulta para que la revise un tutor. La próxima "
            "vez, si nos das tu código de estudiante, podemos dirigirla directo a "
            "tu tutor asignado."
        )

    def _respuesta_por_codigo(self, codigo):
        datos = self.tutores.buscar(codigo)
        if datos:
            respuesta = f"Tu tutor académico asignado es el/la docente {datos['tutor']}."
            return {"id": None, "categoria": "TUTOR_ASIGNADO", "respuesta": respuesta}, 1.0
        return {
            "id": None, "categoria": "TUTOR_ASIGNADO",
            "respuesta": (
                f"No encontré el código {codigo} en la lista de tutorías del "
                "semestre actual. Verifica que sea tu código universitario "
                "correcto o consulta directamente con la Dirección de Escuela."
            ),
        }, 1.0

    def buscar_respuesta(self, consulta, codigo_conocido=None):
        """Punto de entrada único para CLI y web: intenta resolver por
        código de estudiante o conteo de tutores (datos exactos) antes de
        caer al TF-IDF.

        `codigo_conocido` es el código que el propio llamador (el bucle
        del CLI, o la sesión web vía flask.session) ya recuerda de turnos
        anteriores de ESTA conversación. El bot en sí no guarda ese dato
        como atributo de instancia porque en la web una sola instancia de
        SIRACTU_Bot se comparte entre todas las personas que usan el chat
        a la vez — guardarlo aquí filtraría el código de un estudiante a
        la conversación de otro.
        """
        codigo_en_mensaje = self.tutores.extraer_codigo(consulta)

        if self.tutores.es_consulta_de_conteo(consulta) and self.tutores.tutores:
            n_docentes, n_estudiantes = self.tutores.contar_tutores()
            respuesta = (
                f"Actualmente hay {n_docentes} docentes-tutores asignados en la "
                f"Escuela de Ingeniería Informática y de Sistemas, cubriendo a "
                f"{n_estudiantes} estudiantes en este semestre."
            )
            return {"id": None, "categoria": "TUTOR_ASIGNADO", "respuesta": respuesta}, 1.0

        if self.tutores.es_consulta_de_carga(consulta):
            respuesta = (
                "El número de tutorados por cada profesor no supera los veinticinco "
                "(25) estudiantes en la medida de lo posible (Art. 14.2 del Reglamento "
                "de Tutoría). Si necesitas saber cuántos estudiantes tiene exactamente "
                "tu tutor asignado, esa cifra específica solo la maneja la Dirección de "
                "Escuela."
            )
            return {"id": None, "categoria": "TUTORIA", "respuesta": respuesta}, 1.0

        # Intención explícita de identidad ("¿quién es mi tutor?", "¿cómo se
        # llama mi tuto?"): usa el código de este mensaje o, si no lo trae,
        # el que el alumno ya dio antes en la misma sesión (codigo_conocido).
        if self.tutores.es_consulta_de_identidad(consulta):
            codigo = codigo_en_mensaje or codigo_conocido
            if codigo:
                return self._respuesta_por_codigo(codigo)
            return {
                "id": None, "categoria": "TUTOR_ASIGNADO",
                "respuesta": "Para decirte quién es tu tutor necesito tu código de estudiante. ¿Cuál es?",
            }, 1.0

        # Mención general de "tutor"/"tuto" junto a un código en el mismo
        # mensaje (ej. "mi tutor 123456"), sin ser una pregunta de identidad
        # explícita. Si no hay código aquí, se deja caer al TF-IDF para no
        # romper preguntas conceptuales genéricas ("qué es un tutor", etc.).
        if self.tutores.es_consulta_de_tutor(consulta) and codigo_en_mensaje:
            return self._respuesta_por_codigo(codigo_en_mensaje)

        resultado, confianza = self.kb.buscar(consulta)
        self.ultima_consulta_sin_responder = None if resultado else consulta
        return resultado, confianza

    def ejecutar(self):
        print("\n" + "="*60)
        print(" SIRACTU v3.0 - Escuela de Ingeniería Informática y de Sistemas")
        print("="*60)
        print("Hola! Soy tu asistente especializado en Tutorías y Gestión Académica.")
        print("Puedes preguntar sobre la malla, prácticas, especialidades o tutorías.")
        print("Escribe 'salir' para terminar.\n")

        recordatorio = self.recordatorios.mensaje()
        if recordatorio:
            print(recordatorio + "\n")

        codigo_estudiante = None  # memoria local de esta conversacion (CLI = un solo usuario)

        while True:
            consulta = input("Tú: ").strip()
            if consulta.lower() in ["salir", "exit", "quit"]:
                print("\nHasta luego. ¡Éxitos en tu carrera académica!")
                break

            if consulta.lower().startswith("escalar") and self.ultima_consulta_sin_responder:
                codigo = self.tutores.extraer_codigo(consulta) or codigo_estudiante
                mensaje = self.escalar_a_tutor(self.ultima_consulta_sin_responder, codigo)
                print(f"\n{mensaje}\n")
                continue

            codigo_detectado = self.tutores.extraer_codigo(consulta)
            if codigo_detectado:
                codigo_estudiante = codigo_detectado

            resultado, confianza = self.buscar_respuesta(consulta, codigo_conocido=codigo_estudiante)

            if resultado:
                print(f"\n[Categoría: {resultado['categoria']} | Confianza: {confianza:.2f}]")
                print("-" * 40)
                print(resultado['respuesta'])
                print("-" * 40)
            else:
                print("\nLo siento, no tengo información precisa sobre eso.")
                print("Escribe 'escalar <tu codigo de estudiante>' para que un tutor humano revise tu consulta.\n")

if __name__ == "__main__":
    bot = SIRACTU_Bot()
    bot.ejecutar()
