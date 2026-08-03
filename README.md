# SIRACTU v3.0 - Sistema Inteligente de Respuesta Automática para Tutorías Académicas

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![IA](https://img.shields.io/badge/Field-Artificial%20Intelligence-orange.svg)
![University](https://img.shields.io/badge/University-UNSAAC-red.svg)

**SIRACTU** es un asistente conversacional inteligente diseñado para optimizar la gestión del conocimiento y el soporte de tutorías en la Escuela Profesional de Ingeniería Informática y de Sistemas de la **Universidad Nacional de San Antonio Abad del Cusco (UNSAAC)**.

---

## 🚀 Características Principales

- **Motor de IA Determinista:** Utiliza el algoritmo **TF-IDF** y **Similitud de Coseno** para garantizar respuestas verídicas basadas estrictamente en la normativa universitaria.
- **Arquitectura Profesional:** Implementado bajo el paradigma de **Programación Orientada a Objetos (POO)**, facilitando su mantenimiento y escalabilidad.
- **NLP Avanzado:** Procesamiento de lenguaje natural que incluye normalización, eliminación de stopwords y tokenización optimizada para el español.
- **Base de Conocimiento Curada:** 120 entradas (390 vectores TF-IDF) organizadas en 18 categorías: tutoría, malla curricular, especialidades, prácticas pre-profesionales, acreditación ICACIT, matrícula, trámites académicos, grados y títulos, bienestar universitario, servicios TIC, admisión, investigación y más.

---

## 📂 Estructura del Repositorio

- `/src`: Código fuente del motor del chatbot (clases `NLPProcessor`, `KnowledgeBase`, `SIRACTU_Bot`).
- `/scripts`: Scripts auxiliares de generación de documentos (PDFs de entregables).
- `/docs`: Documentación técnica, marco teórico, artículos y reportes en formato PDF y Markdown.
- `/templates`: Plantilla HTML de la interfaz web (Flask).
- `/static`: Recursos estáticos (CSS/JS) de la interfaz web.
- `app.py`: Interfaz web del chatbot (Flask).
- `SIRACTU_Chatbot.ipynb`: Notebook ejecutable en Google Colab (sin instalación local).
- `sesiones_log.txt`: Registro histórico de consultas realizadas al chatbot.
- `README.md`: Guía principal del proyecto.
- `requirements.txt`: Dependencias necesarias para ejecutar el proyecto.

---

## 🔗 Repositorio Git

```
https://github.com/007chino/SIRACTU
```

---

## 🛠️ Instalación y Uso

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/007chino/SIRACTU.git
   cd SIRACTU
   ```

2. **Instalar dependencias** (opcional; el motor principal solo usa la biblioteca estándar de Python):
   ```bash
   pip install -r requirements.txt
   ```

3. **Ejecutar el asistente por consola (CLI):**
   ```bash
   python src/REPOSITORIO_TECNICO_SIRACTU.py
   ```

4. **Probar sin instalar nada (Google Colab):**
   Abre el notebook directamente en el navegador:
   ```
   https://colab.research.google.com/github/007chino/SIRACTU/blob/main/SIRACTU_Chatbot.ipynb
   ```

5. **Canal WhatsApp (Twilio Sandbox):**

   SIRACTU expone un webhook en `POST /whatsapp` compatible con el Sandbox de WhatsApp de Twilio (no requiere verificación de Meta Business ni dependencias extra — usa solo la librería estándar para armar la respuesta TwiML).

   a. Crea una cuenta gratis en [twilio.com](https://www.twilio.com/) y activa el **WhatsApp Sandbox** en *Messaging &rarr; Try it out &rarr; Send a WhatsApp message*. Únete desde tu propio WhatsApp con el código `join palabra-clave` que te muestra Twilio.

   b. Usa los scripts incluidos para levantar todo con un solo comando:
      ```powershell
      powershell -ExecutionPolicy Bypass -File .\iniciar_whatsapp.ps1
      ```
      Esto corre `app.py`, abre un túnel público con [cloudflared](https://github.com/cloudflare/cloudflared) (no requiere cuenta, a diferencia de ngrok) y te copia al portapapeles la URL del webhook (ej. `https://xxxx.trycloudflare.com/whatsapp`). Para apagar todo: `.\detener_whatsapp.ps1`.
      Si no tienes `cloudflared.exe`, descárgalo una vez a tu carpeta de usuario:
      ```powershell
      Invoke-WebRequest -Uri "https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-windows-amd64.exe" -OutFile "$env:USERPROFILE\cloudflared.exe"
      ```

   c. En Twilio, pestaña **"Sandbox settings"**, pega esa URL en *"When a message comes in"* (método `POST`) y dale **Save**.

   d. Listo — ya puedes chatear con SIRACTU por WhatsApp. La memoria de conversación (código de estudiante, escalamiento) se maneja por número de teléfono, aislada entre usuarios, igual que en la web.

   ⚠️ El túnel de `cloudflared` genera una **URL nueva cada vez que lo reinicias** — si cierras la terminal, tendrás que repetir el paso (b) y actualizar la URL en Twilio.

---

## 📖 Marco Teórico y Documentación

El proyecto incluye documentación técnica completa en `/docs`, entre ella:
- [Artículo Técnico - Entregable 2 (PDF)](docs/Entregable_2_SIRACTU.pdf)
- [Marco Teórico SIRACTU (PDF)](docs/MARCO_TEORICO_SIRACTU_APA.pdf)
- [Paper Técnico - SIRACTU Final (PDF)](docs/PAPER_TECNICO_SIRACTU_FINAL.pdf)
- [Corpus Documental (PDF)](docs/CORPUS_DOCUMENTAL_SIRACTU_FINAL.pdf)

---

## 👥 Integrantes del Equipo

| Nombre | Código |
| :--- | :--- |
| **Mirian Lucero Ancco Ancalla** | 225416 |
| **Wilfredo Chino Choquenaira** | 141002 |
| **Farfan Gomez Gisel Dayana** | 230601 |
| **Daniela Rosario Tinco Huaman** | 230605 |

---

## ⚖️ Licencia

Este proyecto está bajo la Licencia MIT. Consulta el archivo `LICENSE` para más detalles.

---
*Desarrollado para la asignatura de Inteligencia Artificial - UNSAAC 2026.*
