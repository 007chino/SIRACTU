# MARCO TEÓRICO: GESTIÓN DEL CONOCIMIENTO Y CHATBOTS EN ENTORNOS UNIVERSITARIOS (SIRACTU)

**Curso:** Inteligencia Artificial | **Ciclo:** 2026-1  
**Institución:** Universidad Nacional de San Antonio Abad del Cusco (UNSAAC)  
**Normativa de Redacción:** Estándar APA 7ma Edición  
**Versión:** 3.0 (Actualizado Segunda Entrega — Arquitectura POO + Google Colab)

---

## 1. INTRODUCCIÓN Y CONTEXTUALIZACIÓN

### 1.1. Definición del Problema
En la era de la transformación digital, las instituciones de educación superior enfrentan el reto de gestionar volúmenes masivos de información administrativa y académica. La Escuela Profesional de Ingeniería Informática y de Sistemas de la UNSAAC no es la excepción. Los estudiantes a menudo se encuentran con barreras burocráticas o falta de claridad en los procesos de tutoría, lo que puede derivar en deserción o bajo rendimiento académico. El 80% de las consultas recibidas por los tutores son de carácter informativo y repetitivo, lo que satura los canales de comunicación humana.

### 1.2. Justificación de la IA
El uso de sistemas conversacionales (Chatbots) basados en Procesamiento de Lenguaje Natural (PLN) ofrece una solución escalable. A diferencia de las bases de datos tradicionales, un chatbot permite una interacción intuitiva y una recuperación de información ágil mediante algoritmos de similitud semántica.

---

## 2. FUNDAMENTACIÓN TEÓRICA

### 2.1. Procesamiento de Lenguaje Natural (PLN)
El PLN es una rama de la Inteligencia Artificial que permite a las máquinas entender y procesar el lenguaje humano. En el contexto de SIRACTU, se utilizan técnicas de preprocesamiento como:
*   **Tokenización:** División de texto en unidades mínimas (palabras).
*   **Eliminación de Stopwords:** Filtrado de palabras comunes (preposiciones, artículos) que no aportan valor semántico.
*   **Lematización / Stemming:** Reducción de palabras a su raíz para unificar términos similares.

### 2.2. Modelo de Espacio Vectorial y TF-IDF
El algoritmo central seleccionado para SIRACTU es el **Term Frequency - Inverse Document Frequency (TF-IDF)**. Esta técnica estadística evalúa la importancia de una palabra en un documento en relación con un corpus completo.
*   **TF (Frecuencia de Término):** Mide cuántas veces aparece una palabra en una respuesta.
*   **IDF (Frecuencia Inversa de Documento):** Penaliza las palabras que aparecen en demasiadas respuestas (como "el", "de"), resaltando términos específicos (como "tutoría", "condicionado").

### 2.3. Similitud de Coseno
Para encontrar la respuesta más adecuada a una pregunta de un estudiante, se utiliza la **Similitud de Coseno**, que calcula el ángulo entre el vector de la pregunta y los vectores de las respuestas en el corpus. Un valor cercano a 1 indica una alta correlación semántica.

---

## 3. ESTADO DEL ARTE Y REVISIÓN BIBLIOGRÁFICA (MATRIZ APA)

A continuación se presenta una matriz detallada de las fuentes consultadas, siguiendo los lineamientos de la APA 7ma Edición.

| Autor(es) y Año | Título / Fuente | Técnica de IA Empleada | Hallazgos Principales |
| :--- | :--- | :--- | :--- |
| Ranoliya, B. R., et al. (2017) | *Chatbot for university related FAQs*. IEEE. | Naive Bayes + AIML | Lograron una precisión del 82%. Destacan la importancia de un corpus bien estructurado. |
| Kazi, H., et al. (2019) | *Chatbot-based student info system*. IJACSA. | TF-IDF + Similitud | Demostraron que el TF-IDF es superior a las reglas rígidas en contextos de preguntas abiertas. |
| Clarizia, F., et al. (2019) | *4LAB: A chatbot for teaching*. Procedia CS. | BERT Fine-tuned | El uso de Transformers eleva la precisión al 91%, pero requiere recursos de GPU elevados. |
| Calvo, X., et al. (2021) | *Sistemas conversacionales en LATAM*. RITE. | TF-IDF + Reglas | Adaptación al español peruano. Sugieren el uso de diccionarios de sinónimos locales. |
| Gupta, S. (2020) | *Advanced NLP for Chatbots*. Springer. | Word Embeddings | Las representaciones vectoriales profundas ayudan a entender el contexto, no solo palabras clave. |
| Rodriguez, M. (2022) | *IA en la educación peruana*. REID. | Híbrido (Heurísticas) | Resalta la necesidad de cumplir con leyes de protección de datos personales (LPDP). |

---

## 4. PROGRAMACIÓN ORIENTADA A OBJETOS APLICADA AL CHATBOT

### 4.1. Justificación del Paradigma POO
La **Programación Orientada a Objetos (POO)** permite estructurar sistemas complejos en módulos cohesivos, favoreciendo la mantenibilidad, reutilización y escalabilidad del código. En SIRACTU v3.0 se adoptó este paradigma para separar claramente las responsabilidades del sistema conversacional en tres capas independientes.

### 4.2. Arquitectura de Clases de SIRACTU v3.0

**Clase `NLPProcessor`** — Capa de Procesamiento Lingüístico  
Encapsula todos los algoritmos de tratamiento del lenguaje natural:
- `normalizar(texto)`: elimina tildes y puntuación mediante `unicodedata.NFKD`.
- `tokenizar(texto)`: divide el texto en tokens y filtra stopwords en español.
- `calcular_tf(tokens)`: calcula la frecuencia relativa de cada término.
- `construir_idf(corpus)`: genera el mapa IDF global del corpus.
- `vector_tfidf(tokens, idf)`: produce el vector de representación semántica.
- `similitud_coseno(v1, v2)`: mide la similitud entre dos vectores.

**Clase `KnowledgeBase`** — Capa de Gestión del Conocimiento  
Administra el corpus documental y el índice vectorial:
- Corpus de **38 entradas** organizadas en 6 categorías: `ACADEMICO`, `ESPECIALIDAD`, `PRACTICAS`, `ACREDITACION`, `TUTORIA` y `BIENESTAR`.
- El método `_construir_indice()` vectoriza 141 variantes de preguntas al iniciar el sistema, evitando cómputo repetitivo en cada consulta.
- El método `buscar(consulta, umbral=0.15)` retorna la respuesta con mayor similitud coseno, aplicando un umbral mínimo de confianza.

**Clase `SIRACTU_Bot`** — Capa de Interacción  
Coordina el flujo conversacional:
- Instancia y conecta `NLPProcessor` y `KnowledgeBase`.
- Registra el historial de consultas con su nivel de confianza.
- Expone el método `consultar(texto)` para integración tanto en CLI como en Google Colab.

### 4.3. Ventajas del Diseño POO en SIRACTU
| Principio POO | Aplicación en SIRACTU |
|:---|:---|
| **Encapsulamiento** | Cada clase oculta su implementación interna |
| **Cohesión** | NLP, datos y conversación son módulos independientes |
| **Extensibilidad** | Se puede añadir nuevas categorías sin modificar NLPProcessor |
| **Reutilización** | NLPProcessor puede usarse en otros proyectos NLP |

### 4.4. Entorno de Desarrollo: Google Colab
El sistema fue implementado y documentado como un **notebook de Google Colab** (formato `.ipynb`), lo que permite:
- Ejecutar el chatbot directamente desde el navegador sin instalar dependencias locales.
- Presentar el marco teórico, el código y las pruebas en un mismo documento interactivo.
- Compartir y reproducir los resultados de forma sencilla mediante un enlace público.
- El notebook usa únicamente la **biblioteca estándar de Python** (`re`, `math`, `unicodedata`, `collections`, `datetime`), sin dependencias externas.

---

## 5. ANÁLISIS COMPARATIVO DE TECNOLOGÍAS

Para el proyecto SIRACTU, se evaluaron tres enfoques principales:

1.  **Reglas Basadas en Patrones (AIML):** Fácil de implementar pero muy rígido. No maneja bien las variaciones del lenguaje humano.
2.  **Modelos de Aprendizaje Profundo (LLMs):** Alta capacidad de comprensión, pero difíciles de controlar (alucinaciones) y costosos de implementar localmente.
3.  **Recuperación Basada en Similitud (TF-IDF):** **Elegido por el equipo.** Ofrece control total sobre las respuestas, es determinista (no inventa información) y funciona eficientemente en servidores estándar.

---

## 6. RELEVANCIA INSTITUCIONAL (UNSAAC)

La implementación de SIRACTU se alinea con la Resolución de Consejo Universitario **N° CU-0220-2017-UNSAAC**, que establece el Reglamento de Tutoría Académica. Este reglamento exige que el acompañamiento sea constante y accesible. El chatbot actúa como un primer nivel de soporte (Nivel 0), derivando casos complejos a tutores humanos solo cuando es estrictamente necesario.

---

## 7. CONCLUSIONES DEL MARCO TEÓRICO

El análisis realizado confirma que la viabilidad técnica de un chatbot para la UNSAAC depende de la calidad del corpus documental. Se ha decidido priorizar un modelo de recuperación de información (Information Retrieval) sobre uno generativo para garantizar que la información brindada al estudiante sea 100% verídica y basada estrictamente en la normativa universitaria vigente.

---

## 8. REFERENCIAS BIBLIOGRÁFICAS (APA)

*   American Psychological Association. (2020). *Publication manual of the American Psychological Association* (7th ed.).
*   Kazi, H., et al. (2019). Chatbot-based student information system. *International Journal of Advanced Computer Science and Applications*, 10(8).
*   Ranoliya, B. R., Raghuwanshi, N., & Singh, S. (2017). Chatbot for university related FAQs. *2017 International Conference on Advances in Computing, Communications and Informatics (ICACCI)*. IEEE.
*   UNSAAC. (2017). *Reglamento de Tutoría Académica de Pregrado*. Resolución N° CU-0220-2017-UNSAAC.
*   Gamma, E., Helm, R., Johnson, R., & Vlissides, J. (1994). *Design patterns: Elements of reusable object-oriented software*. Addison-Wesley.
*   Jurafsky, D., & Martin, J. H. (2023). *Speech and language processing* (3rd ed. draft). Stanford University. https://web.stanford.edu/~jurafsky/slp3/
*   Salton, G., & Buckley, C. (1988). Term-weighting approaches in automatic text retrieval. *Information Processing & Management*, 24(5), 513–523.
