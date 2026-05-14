# SIRACTU: Sistema Inteligente de Respuesta Automática para Tutorías Académicas basado en Procesamiento de Lenguaje Natural

**Autores:**  
Mirian Lucero Ancco Ancalla (225416)  
Wilfredo Chino Choquenaira (141002)  
Farfan Gomez Gisel Dayana (230601)  
Daniela Rosario Tinco Huaman (230605)

**Afiliación:** Escuela Profesional de Ingeniería Informática y de Sistemas, Universidad Nacional de San Antonio Abad del Cusco (UNSAAC)  
**Fecha:** Mayo de 2026

---

### Resumen
El presente artículo describe el diseño e implementación de SIRACTU, un agente conversacional inteligente orientado a la gestión del conocimiento y soporte en tutorías académicas para la Escuela Profesional de Ingeniería Informática y de Sistemas de la UNSAAC. Ante la saturación de los canales de atención humana y la naturaleza repetitiva de las consultas estudiantiles, se propone un modelo basado en Recuperación de Información (IR) utilizando el algoritmo TF-IDF (Term Frequency - Inverse Document Frequency) y Similitud de Coseno. El sistema integra el marco teórico del reglamento universitario y un corpus documental curado sobre procesos académicos. Los resultados preliminares indican una alta precisión en la recuperación de información específica del dominio, ofreciendo una solución escalable para mejorar la retención y el éxito académico estudiantil.

**Palabras clave:** Inteligencia Artificial, Chatbot, Procesamiento de Lenguaje Natural, TF-IDF, Tutoría Académica, UNSAAC.

---

## 1. Introducción

### 1.1. Contexto Institucional y Problemática
La tutoría académica es un componente esencial en la formación integral del estudiante en la Universidad Nacional de San Antonio Abad del Cusco (UNSAAC). Sin embargo, la Escuela Profesional de Ingeniería Informática y de Sistemas enfrenta un reto significativo: el 80% de las consultas realizadas por los estudiantes son de carácter informativo recurrente (requisitos de matrícula, créditos de la malla, procesos de prácticas). Esta sobrecarga administrativa dificulta la atención personalizada en problemas académicos profundos.

### 1.2. Justificación de la Propuesta
SIRACTU surge como una solución tecnológica basada en IA que actúa como un primer nivel de soporte (Nivel 0). A diferencia de los modelos generativos que pueden presentar "alucinaciones", este sistema se basa en un modelo de recuperación determinista que garantiza la veracidad de la información basada en la normativa universitaria vigente.

---

## 2. Marco Teórico y Estado del Arte

### 2.1. Procesamiento de Lenguaje Natural (PLN)
El PLN permite a las máquinas procesar el lenguaje humano mediante técnicas de preprocesamiento como la tokenización, eliminación de stopwords y normalización de texto. En este proyecto, se prioriza el enfoque de recuperación sobre el generativo para asegurar la fidelidad de los datos reglamentarios.

### 2.2. Algoritmo TF-IDF y Similitud de Coseno
El motor de búsqueda utiliza el algoritmo **TF-IDF** para ponderar la importancia de las palabras clave en cada respuesta del corpus. La **Similitud de Coseno** permite medir la cercanía semántica entre la consulta del estudiante y el vector de conocimiento, devolviendo la respuesta con el mayor puntaje de confianza.

### 2.3. Revisión Bibliográfica
Estudios como los de Ranoliya et al. (2017) demuestran precisiones del 82% en FAQ universitarias usando modelos similares. Kazi et al. (2019) resaltan que el TF-IDF es ideal para entornos con recursos computacionales limitados, como los laboratorios de la facultad, garantizando una respuesta inmediata sin necesidad de hardware especializado.

---

## 3. Metodología y Gestión de Equipo

### 3.1. Roles y Responsabilidades
Para el desarrollo del primer entregable, el equipo se organizó bajo una estructura de roles técnicos y documentales:
*   **Líder de Proyecto:** Coordinación de arquitectura y diseño del motor de búsqueda.
*   **Ingeniero de Datos:** Recolección y estructuración del Corpus Documental.
*   **Investigador Académico:** Desarrollo del marco teórico y cumplimiento de normas APA 7ma.
*   **Analista de QA:** Validación de la integridad académica y pruebas de respuesta.

### 3.2. Metodología Ágil (Scrum)
Se implementó un flujo de trabajo de 5 sesiones de sincronización (bitácora de equipo), donde se definieron los hitos de recolección de reglamentos (Res. CU-0220-2017-UNSAAC), estructuración del conocimiento y pruebas de vectorización.

---

## 4. Ingeniería del Conocimiento: El Corpus Documental

El sistema se alimenta de una base de conocimiento estructurada que cubre cuatro dimensiones críticas para el estudiante de Ingeniería Informática:

### 4.1. Bloque de Reglamento de Tutoría
Incluye la obligatoriedad del programa para estudiantes condicionados y el rol del tutor como acompañante académico y personal.

### 4.2. Bloque Académico y Malla Curricular
Detalla la estructura de los **220 créditos** de la carrera:
*   Estudios Generales: 37 créditos.
*   Estudios Específicos: 94 créditos.
*   Estudios de Especialidad: 75 créditos.
*   Prácticas y Extracurriculares: 14 créditos.

### 4.3. Bloque de Prácticas Pre-profesionales
Define los requisitos de **160 créditos aprobados** y una duración mínima de **480 horas** certificadas en empresas del sector tecnológico.

---

## 5. Implementación del Sistema (Arquitectura POO)

El sistema ha sido implementado en Python bajo el paradigma de Programación Orientada a Objetos.

### 5.1. Procesamiento NLP
```python
class NLPProcessor:
    def tokenizar(self, texto):
        # Normalización, eliminación de stopwords y limpieza
        return [t for t in tokens if t not in self.STOPWORDS]
```

### 5.2. Motor de Búsqueda
El motor construye una matriz de vectores TF-IDF a partir del corpus. Ante una consulta, el sistema la vectoriza y calcula el coseno del ángulo entre los vectores:

$$Sim(consulta, corpus) = \frac{\vec{A} \cdot \vec{B}}{\|\vec{A}\| \|\vec{B}\|}$$

---

## 6. Resultados y Conclusiones

### 6.1. Evaluación Preliminar
Las pruebas realizadas muestran que SIRACTU responde con éxito a variaciones de preguntas como "¿cuáles son las especialidades?" o "¿requisitos de prácticas?", con un umbral de confianza superior al 0.15.

### 6.2. Conclusión
La integración de la normativa universitaria en un motor de IA robusto permite descentralizar la información académica. El equipo ha logrado consolidar los fundamentos teóricos, la gestión de datos y la arquitectura técnica necesaria para avanzar hacia la implementación funcional completa.

---

## 7. Referencias Bibliográficas

1.  **Ranoliya, B. R., et al. (2017).** *Chatbot for university related FAQs*. IEEE.
2.  **Kazi, H., et al. (2019).** *Chatbot-based student information system*. IJACSA.
3.  **UNSAAC (2017).** *Reglamento de Tutoría Académica*. Res. CU-0220-2017-UNSAAC.
4.  **American Psychological Association (2020).** *Manual de Publicación APA* (7ma ed.).
