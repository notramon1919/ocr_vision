# 📸 Albarán Extractor IA

Una herramienta minimalista y potente para la extracción automatizada de datos de albaranes y packing lists utilizando Vision LLMs locales a través de **Ollama**.

---

## 📝 Descripción
Este proyecto permite digitalizar documentos físicos (fotos o escaneos) convirtiéndolos en datos estructurados JSON de forma inmediata. El sistema procesa la imagen, extrae cabeceras, tablas de artículos y totales, guardando todo en un registro histórico CSV para su posterior análisis en Excel, bases de datos o ERPs.

## ✨ Características
- **Zero-Cloud:** Todo el procesamiento ocurre localmente mediante Ollama, garantizando la privacidad de los documentos.
- **Multimodal AI:** Utiliza el modelo `qwen2.5vl` optimizado para visión y comprensión de documentos complejos.
- **Detección de Tablas:** Extracción inteligente de códigos, descripciones, cantidades y precios unitarios.
- **Persistent Logging:** Almacenamiento automático y acumulativo en un archivo `datos_extraidos.csv`.

## 📋 Requisitos
- **Python 3.10+**
- **Ollama** instalado y ejecutándose en segundo plano.
- **Modelo Vision:** `ollama pull qwen2.5vl:7b` (o la versión que prefieras configurar en `app.py`).

## 🛠️ Instalación y Setup

1. **Clonar el repositorio:**
   ```bash
   git clone <tu-url-del-repo>
   cd <nombre-del-directorio>
   ```

2. **Instalar dependencias:**
   ```bash
   pip install flask flask-cors ollama
   ```

3. **Preparar el modelo:**
   Asegúrate de que Ollama tiene el modelo descargado antes de empezar:
   ```bash
   ollama run qwen2.5vl:7b
   ```

## 📂 Estructura del Proyecto
```text
.
├── app.py              # Backend Flask e integración con el motor de IA
├── index.html          # Interfaz web de usuario (Frontend)
├── datos_extraidos.csv # Base de datos local en formato CSV (generada al usar)
├── .gitignore          # Archivos excluidos del control de versiones
└── README.md           # Documentación del proyecto
```

## 🚀 Ejecución

1. **Iniciar el servidor:**
   Ejecuta el script principal de Python:
   ```bash
   python app.py
   ```

2. **Acceder a la interfaz:**
   Abre tu navegador y dirígete a:
   `http://localhost:5000`

3. **Procesar Documentos:**
   - Arrastra o selecciona la imagen de un albarán.
   - El sistema mostrará un mensaje de éxito una vez procesado.
   - Utiliza el botón **"Descargar registro (CSV)"** para obtener el historial completo de extracciones.

## 📝 Notas A Tener En Cuenta

1. El modelo se puede cambiar en cualquier momento para usar el preferido. (Predeterminado Qwen/qwen2.5vl:7b)
2. Estar seguro que el modelo que pone tiene la capacidad o está especialziado en Visión.

---
*Desarrollado para mejorar la eficiencia en flujos de trabajo logísticos y administrativos.*
```