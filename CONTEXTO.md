# 🛠️ Buscador de Proyectos CNC & Carpintería

Este proyecto es un explorador de archivos personalizado diseñado para optimizar la búsqueda de dibujos técnicos y archivos de producción en un entorno de carpintería industrial.

## 📋 Contexto del Proyecto
El sistema aborda el problema de la dispersión de archivos organizados por Año/Mes/Proyecto, permitiendo una búsqueda global instantánea con una interfaz moderna y rápida.

## 🚀 Tecnologías Utilizadas
* **Lenguaje:** Python 3.x
* **Interfaz Gráfica (GUI):** `customtkinter` (basada en Tkinter pero con estética de Windows 11).
* **Entorno Virtual:** `venv` para aislamiento de dependencias.
* **Persistencia:** JSON (`config.json`) para guardar la ruta raíz de los dibujos.
* **Librerías Nativas:**
    * `os`: Para escaneo del sistema de archivos.
    * `json`: Manejo de configuración.
    * `time`: Para obtención de fechas de modificación.

## 🏗️ Arquitectura y Lógica
1.  **Indexación Inteligente:** El programa realiza un `os.walk` sobre la ruta configurada, capturando rutas completas y metadatos (fecha de modificación).
2.  **Filtrado Estilo jQuery:** Utiliza un rastro de variable (`trace_add`) en el campo de texto. Cada vez que el usuario escribe, el programa limpia la lista actual y filtra la lista maestra de archivos en memoria (sin volver a leer el disco), lo que garantiza velocidad.
3.  **Jerarquía Visual:** Los resultados aplican una sangría (`padx`) dinámica basada en la profundidad de la subcarpeta y utilizan prefijos de árbol (`└──`).
4.  **Doble Acción:** * **Acción Principal:** Abre el archivo con el programa predeterminado (ej. AutoCAD para `.dwg`).
    * **Acción de Carpeta:** Abre el explorador de Windows en la ubicación contenedora.

## 📂 Tipos de Archivos Soportados
* **Dibujo/Diseño:** `.dwg`, `.dxf`, `.f3d`
* **Documentación:** `.pdf`
* **Producción CNC:** `.out`
* **Imágenes:** `.png`, `.jpg`

## 🛠️ Comandos de Instalación
```bash
# Crear entorno virtual
python -m venv venv

# Activar (Windows)
.\venv\Scripts\activate

# Instalar dependencias
pip install customtkinter