# PDF Translator Pipeline (English to Spanish)

Este proyecto es una herramienta en Python diseñada para automatizar la traducción de libros o documentos PDF del inglés al español. Utiliza procesamiento local mediante modelos de lenguaje (LLMs) a través de **Ollama**, extrayendo el contenido original, fragmentándolo para optimizar la traducción, preservando las imágenes y volviendo a compilar el resultado en un archivo PDF con un formato limpio.

---

# Características

- **Extracción inteligente:**  
  Separa texto e imágenes de un PDF original utilizando heurísticas basadas en el tamaño de fuente para identificar títulos principales y texto de cuerpo de manera automática.

- **Traducción local preservando Markdown:**  
  Envía el contenido estructurado a una API local de Ollama. El sistema está optimizado para mantener intactas las rutas de imágenes, negritas, cursivas y encabezados.

- **Fragmentación automatizada (Chunking):**  
  Divide documentos extensos respetando los saltos de párrafo para no cortar oraciones a la mitad y evitar saturar el contexto del modelo.

- **Compilación profesional a PDF:**  
  Reúne los fragmentos traducidos, genera un archivo estructurado en HTML y lo compila de vuelta a PDF usando **WeasyPrint** con estilos CSS limpios.

---

# Requisitos Previos

Antes de ejecutar el script, asegúrate de tener instalado lo siguiente en tu sistema:

1. **Python 3.8+**

2. **Ollama** instalado y ejecutándose en segundo plano.

3. El modelo de tu elección descargado en Ollama (por defecto utiliza `llama3`, pero puedes usar `mistral`, `gemma`, etc.):

```bash
ollama run llama3
```

4. **Dependencias del sistema para WeasyPrint**

WeasyPrint requiere ciertas librerías de renderizado en el sistema operativo (como `pango` y `cairo`).

## En macOS (usando Homebrew)

```bash
brew install python cairo pango gdk-pixbuf libffi
```

## En Ubuntu/Debian

```bash
sudo apt-get install build-essential python3-dev python3-pip python3-setuptools python3-wheel python3-cffi libcairo2 libpango-1.0-0 libpangocairo-1.0-0 libgdk-pixbuf2.0-0 libffi-dev shared-mime-info
```

---

# Instalación

1. Clona este repositorio o descarga los archivos en un directorio local.

2. Instala las dependencias de Python requeridas ejecutando:

```bash
pip install -r requirements.txt
```

Las dependencias principales que se instalarán son:

- `PyMuPDF (fitz)`
- `WeasyPrint`
- `markdown`
- `requests`

---

# Modo de Uso

El pipeline se controla completamente desde el archivo central `main.py`.

Solo necesitas pasarle la ruta del PDF que deseas traducir.

## Comando Básico

```bash
python main.py /ruta/a/tu/libro.pdf
```

## Opciones y Parámetros Disponibles

Puedes personalizar la ejecución utilizando los siguientes argumentos en la terminal:

```bash
python main.py /ruta/a/tu/libro.pdf --model mistral --api http://localhost:11434/api/generate
```

### Parámetros

- `--model`  
  Especifica el modelo de Ollama que deseas utilizar.  
  **Por defecto:** `llama3`

- `--api`  
  Permite cambiar la URL de la API de Ollama si corre en otro puerto o servidor.  
  **Por defecto:** `http://localhost:11434/api/generate`

- `--skip-translation`  
  Salta la fase de traducción y utiliza el texto original en inglés.  
  Es muy útil para probar la extracción y la generación del PDF final sin gastar tiempo de procesamiento del LLM.

---

# Estructura del Código

El proyecto está modularizado de la siguiente manera para facilitar su mantenimiento:

## `main.py`

El orquestador del proyecto. Define los argumentos de consola y ejecuta las fases en orden secuencial.

## `extractor.py`

Abre el PDF, extrae el texto, guarda las imágenes en alta resolución y genera un archivo Markdown intermedio (`libro_en.md`).

## `chunker.py`

Toma el Markdown original y lo divide en fragmentos de texto pequeños (aproximadamente 800 palabras) respetando los límites de los párrafos.

## `translator.py`

Conecta con Ollama enviando los fragmentos junto a un prompt del sistema estricto para garantizar que la traducción sea precisa y no destruya el formato Markdown.

## `compiler.py`

Toma los fragmentos traducidos, los une en un documento final (`libro_es.md`), los transforma a HTML y genera el PDF resultante (`libro_es.pdf`) aplicando estilos tipográficos y de espaciado mediante CSS.

---

# Resultados

Por defecto, todos los archivos generados durante el proceso se guardarán de forma organizada en tu directorio de descargas:

```text
/Users/ainhoaperezgonzalez/Downloads/librosTraducidos/[nombre_de_tu_libro]/
```

Dentro de esta carpeta encontrarás:

- `images/`  
  Las imágenes extraídas del documento original.

- `libro_en.md`  
  El manuscrito extraído en inglés estructurado en Markdown.

- `libro_es.md`  
  El manuscrito final traducido al español.

- `libro_es.pdf`  
  Tu nuevo libro traducido y maquetado en PDF.