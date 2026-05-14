# INFORME DE PRESENTACIÓN TÉCNICA: PROYECTO SIRACTU (AVANCE 1)

**Sistema Inteligente de Respuesta Automática para Tutorías Académicas**  
**Escuela Profesional de Ingeniería Informática y de Sistemas - UNSAAC**  
**Asignatura:** Inteligencia Artificial | **Semestre:** 2026-I

---

## 1. RESUMEN EJECUTIVO
El proyecto SIRACTU busca optimizar el proceso de tutoría académica mediante un agente conversacional basado en técnicas de Inteligencia Artificial. En este primer avance, se presenta la base de conocimiento estructurada, la justificación teórica y la arquitectura lógica del sistema. El objetivo es proporcionar una herramienta que reduzca la carga administrativa de los tutores y mejore la experiencia informativa del estudiante.

---

## 2. ESTRUCTURA DE LA PRESENTACIÓN (CONTENIDO DETALLADO)

### DIAPOSITIVA 1: Portada Institucional
*   **Elementos Visuales:** Logo de la UNSAAC, Título del Proyecto (SIRACTU v3.0).
*   **Identificación:** 
    *   Facultad de Ingeniería Eléctrica, Electrónica, Informática y Mecánica.
    *   Equipo de Desarrollo: Integrante 1, Integrante 2, Integrante 3, Integrante 4.
*   **Mensaje Clave:** Innovación en la gestión del conocimiento universitario mediante IA.

### DIAPOSITIVA 2: El Problema de la Tutoría en la UNSAAC
*   **Análisis Situacional:** El crecimiento de la población estudiantil ha superado la capacidad de respuesta personalizada de los tutores.
*   **Puntos Críticos:**
    *   Desinformación sobre reglamentos vigentes.
    *   Consultas repetitivas sobre créditos, mallas y requisitos de prácticas.
    *   Limitación de horarios de atención física.
*   **Objetivo de Impacto:** Disponibilidad 24/7 y respuestas inmediatas.

### DIAPOSITIVA 3: Justificación y Enfoque Tecnológico
*   **¿Por qué Procesamiento de Lenguaje Natural (PLN)?** Permite cerrar la brecha entre el lenguaje humano informal y los datos técnicos del reglamento.
*   **Técnica Seleccionada:** Recuperación de Información mediante similitud semántica.
*   **Ventajas Técnicas:** 
    *   Baja latencia (respuestas en milisegundos).
    *   Fácil mantenimiento de la base de conocimiento.
    *   Independencia de hardware costoso.

### DIAPOSITIVA 4: Diagrama de Arquitectura del Sistema
El sistema se compone de cuatro capas fundamentales:

```mermaid
graph TD
    A[Usuario / Estudiante] --> B[Interfaz de Consola]
    B --> C{Motor de IA}
    C --> D[Preprocesador: Tokenización/Stopwords]
    C --> E[Buscador: TF-IDF + Similitud Coseno]
    D --> E
    E --> F[(Base de Conocimiento / Corpus)]
    F --> G[Respuesta Seleccionada]
    G --> B
```

*   **Descripción del Flujo:** El estudiante ingresa una pregunta, el motor la vectoriza y la compara con el Corpus para devolver la respuesta con mayor puntaje de confianza.

### DIAPOSITIVA 5: Metodología de Construcción del Corpus
*   **Fase 1: Recolección.** Extracción de datos de mallas curriculares y resoluciones universitarias.
*   **Fase 2: Estructuración.** Transformación de texto plano a pares Pregunta/Respuesta.
*   **Fase 3: Validación.** Revisión por parte del analista de QA para asegurar que las respuestas sean precisas y actualizadas al 2026.

### DIAPOSITIVA 6: Muestra del Corpus Documental
*   **Categorías Principales:**
    *   **Reglamento Académico:** Matrícula, condiciones, sanciones.
    *   **Tutoría:** Roles, obligaciones, beneficios.
    *   **Gestión de Carrera:** Malla, créditos, laboratorios.
    *   **Prácticas:** Requisitos, convenios, trámites.

### DIAPOSITIVA 7: Hitos Alcanzados y Próximos Pasos
*   **Logros Actuales:** Marco Teórico completo, Corpus Inicial de 50 entradas, Planificación de Proyecto.
*   **Desafíos Inmediatos:** Programación en Python bajo el paradigma POO (Programación Orientada a Objetos).
*   **Visión a Largo Plazo:** Implementación de una interfaz web y posible integración con APIs de mensajería (Telegram/WhatsApp).

---

## 3. USER STORIES (HISTORIAS DE USUARIO)

| ID | Usuario | Necesidad | Criterio de Aceptación |
| :--- | :--- | :--- | :--- |
| US01 | Estudiante | Saber qué cursos llevar en el 5to ciclo. | El bot debe mostrar la lista de cursos del 5to ciclo de la malla 2026. |
| US02 | Estudiante | Conocer los requisitos de prácticas. | El bot debe listar los documentos necesarios y el mínimo de créditos (160). |
| US03 | Tutor | Reducir consultas básicas. | El sistema debe filtrar el 70% de preguntas frecuentes automáticamente. |

---

## 4. ANÁLISIS DE FACTIBILIDAD
*   **Técnica:** Alta. El equipo domina Python y las librerías necesarias.
*   **Operativa:** Alta. No requiere cambios en la infraestructura de la universidad.
*   **Económica:** Proyecto de bajo costo basado en software de código abierto.

---

## 5. CONCLUSIÓN DEL AVANCE 1
El equipo ha sentado las bases conceptuales y estructurales de SIRACTU. La transición hacia el desarrollo de software (Entregable 2) cuenta con una hoja de ruta clara y una base de conocimiento sólida que garantiza el éxito del sistema inteligente.
