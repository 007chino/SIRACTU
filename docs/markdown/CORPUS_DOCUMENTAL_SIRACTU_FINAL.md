# CORPUS DOCUMENTAL ESTRUCTURADO - PROYECTO SIRACTU

**Sistema Inteligente de Respuesta Automática para Tutorías Académicas**  
**Dominio:** Ingeniería Informática y de Sistemas - UNSAAC  
**Versión:** 3.0 (Base de Conocimiento Extendida)

---

## 1. INTRODUCCIÓN AL CORPUS
El presente documento constituye la base de conocimiento fundamental para el motor de inferencia de SIRACTU. Contiene una recopilación exhaustiva de preguntas frecuentes, normativas de tutoría y datos curriculares, estructurados para ser procesados mediante algoritmos de similitud semántica.

---

## 2. METADATOS Y ESTRUCTURA DE DATOS
Cada entrada en este corpus sigue el formato:
*   **ID:** Identificador único.
*   **Categoría:** Área temática (REGLAMENTO, ACADÉMICO, PRÁCTICAS, etc.).
*   **Keywords:** Palabras clave para reforzar la búsqueda.
*   **Preguntas:** Variaciones de la consulta del usuario.
*   **Respuesta:** Información verídica y oficial.

---

## 3. BANCO DE CONOCIMIENTO (ENTRADAS DETALLADAS)

### BLOQUE A: REGLAMENTO GENERAL Y TUTORÍA

*   **ID:** TUT_01 | **Categoría:** REGLAMENTO
*   **Preguntas:** ¿Es obligatoria la tutoría?, ¿Quiénes deben asistir a tutoría?, ¿Tutoría obligatoria?
*   **Respuesta:** Según el Reglamento de Tutoría UNSAAC, la asistencia es **OBLIGATORIA** para estudiantes con matrícula condicionada (observados). Para los estudiantes regulares, la tutoría es voluntaria pero altamente recomendada.

*   **ID:** TUT_02 | **Categoría:** ROLES
*   **Preguntas:** ¿Qué hace mi tutor?, ¿En qué me ayuda el tutor?, ¿Funciones del tutor?
*   **Respuesta:** El tutor brinda orientación académica, apoyo personal, ayuda en la elección de cursos y seguimiento de tu rendimiento para prevenir el abandono escolar.

*   **ID:** MAT_01 | **Categoría:** MATRÍCULA
*   **Preguntas:** ¿Cuántos créditos puedo llevar?, ¿Máximo de créditos por semestre?
*   **Respuesta:** Un estudiante regular puede llevar hasta 22 créditos. Estudiantes en tercio superior pueden solicitar créditos adicionales previa autorización de la Dirección de Escuela.

---

### BLOQUE B: MALLA CURRICULAR Y CRÉDITOS (ING. INFORMÁTICA)

*   **ID:** ACAD_01 | **Categoría:** TOTAL_CRÉDITOS
*   **Preguntas:** ¿Cuántos créditos tiene la carrera?, ¿Total créditos informática?
*   **Respuesta:** El plan de estudios actual consta de un total de **220 créditos** distribuidos a lo largo de 10 semestres académicos.

*   **ID:** ACAD_02 | **Categoría:** ESTUDIOS_GENERALES
*   **Preguntas:** ¿Qué son los estudios generales?, ¿Cuántos créditos de generales son?
*   **Respuesta:** Son los cursos básicos de los dos primeros semestres. Debes completar **37 créditos** en esta área antes de pasar plenamente a los estudios específicos.

*   **ID:** ACAD_03 | **Categoría:** CURSOS_FILTRO
*   **Preguntas:** ¿Cuáles son los cursos más difíciles?, ¿Qué es cálculo I?, ¿Qué es Algoritmos I?
*   **Respuesta:** Históricamente, cursos como Cálculo I, Algoritmos I y Arquitectura de Computadores requieren mayor dedicación. Se recomienda asistir a las tutorías específicas para estos cursos.

---

### BLOQUE C: PRÁCTICAS PRE-PROFESIONALES

*   **ID:** PRAC_01 | **Categoría:** REQUISITOS
*   **Preguntas:** ¿Cuándo puedo hacer prácticas?, ¿Cuántos créditos para prácticas?, ¿Requisitos de PPP?
*   **Respuesta:** Para iniciar tus prácticas pre-profesionales debes haber aprobado al menos **160 créditos** y no tener cursos pendientes de semestres inferiores (1ro al 4to).

*   **ID:** PRAC_02 | **Categoría:** DURACIÓN
*   **Preguntas:** ¿Cuántas horas de práctica son?, ¿Duración de prácticas?
*   **Respuesta:** Debes completar un mínimo de **480 horas** de prácticas en una empresa o institución vinculada a la ingeniería informática, debidamente certificadas.

*   **ID:** PRAC_03 | **Categoría:** TRÁMITE
*   **Preguntas:** ¿Cómo inscribo mis prácticas?, ¿Documentos para prácticas?
*   **Respuesta:** Debes presentar una Carta de Aceptación de la empresa, el Plan de Prácticas y la Solicitud dirigida al Director de Escuela para la emisión de la Resolución correspondiente.

---

### BLOQUE D: ESPECIALIDADES Y EGRESO

*   **ID:** ESP_01 | **Categoría:** ESPECIALIDAD
*   **Preguntas:** ¿Qué especialidades hay?, ¿Líneas de carrera en informática?
*   **Respuesta:** La UNSAAC ofrece especializaciones en: 1) Ingeniería de Software, 2) Inteligencia Artificial y Ciencia de Datos, 3) Ciberseguridad y Redes, 4) Gestión de TI.

*   **ID:** ERE_01 | **Categoría:** EGRESADO
*   **Preguntas:** ¿Cómo obtengo el grado de bachiller?, ¿Requisitos para bachiller?
*   **Respuesta:** Debes haber aprobado los 220 créditos, acreditar conocimiento de un idioma extranjero (Nivel B1) y un curso de herramientas informáticas avanzado.

---

### BLOQUE E: INFRAESTRUCTURA Y SERVICIOS

*   **ID:** SERV_01 | **Categoría:** LABORATORIOS
*   **Preguntas:** ¿Dónde están los laboratorios?, ¿Horario de laboratorios de informática?
*   **Respuesta:** Los laboratorios principales están en el Pabellón de Informática. El horario de acceso libre suele ser de 8:00 AM a 8:00 PM, sujeto a disponibilidad por clases programadas.

*   **ID:** SERV_02 | **Categoría:** BIBLIOTECA
*   **Preguntas:** ¿Hay libros de IA en la biblioteca?, ¿Biblioteca de informática?
*   **Respuesta:** Sí, la biblioteca especializada cuenta con bibliografía actualizada sobre IA, bases de datos y desarrollo de software. También tienes acceso a la biblioteca virtual de la UNSAAC (EBSCO, Scopus).

---

## 4. GUÍA DE CURSOS POR SEMESTRE (SÍNTESIS)
A continuación se detalla la carga académica referencial para los primeros semestres:

| Semestre | Cursos Principales | Créditos |
| :--- | :--- | :--- |
| 1ro | Introducción a la Computación, Cálculo I, Comunicación | 22 |
| 2do | Algoritmos I, Física I, Matemática Discreta I | 22 |
| 3ro | Algoritmos II, Cálculo II, Estadística | 21 |
| 4to | Estructuras de Datos, Base de Datos I, Física II | 22 |

---

## 5. CONCLUSIÓN Y MANTENIMIENTO
Este corpus debe ser actualizado semestralmente por el equipo de SIRACTU para reflejar cambios en las resoluciones de consejo universitario y modificaciones en la malla curricular. La precisión del chatbot depende directamente de la fidelidad de estos datos.
