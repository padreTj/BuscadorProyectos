# Buscador de Proyectos CNC — v0.1 Alpha

Explorador de archivos personalizado para búsqueda rápida de dibujos técnicos y archivos de producción. Diseñado para entornos de carpintería industrial con archivos organizados por Año/Mes/Proyecto.

---

## Características

- Búsqueda instantánea con filtrado en memoria (sin releer el disco)
- Filtros por tipo: DWG, PDF, OUT, CARPETAS
- Resultados ordenados por fecha de modificación (más reciente primero)
- Rutas relativas para una lectura limpia
- **Arrastre de archivos directo** desde la app a Outlook, Teams o cualquier carpeta
- **Auto-refresh al ganar foco** — si guardas un archivo y cambias de escritorio, la app re-escanea automáticamente
- Configuración de carpeta raíz persistente entre sesiones

## Requisitos

- Windows 10 / 11
- Python 3.10 o superior → https://www.python.org/downloads/

---

## Instalación

### 1. Descargar el proyecto

Copia la carpeta del proyecto a la PC de destino.

### 2. Crear el entorno virtual

Abre una terminal dentro de la carpeta del proyecto y ejecuta:

```bash
python -m venv venv
```

### 3. Activar el entorno virtual

```bash
venv\Scripts\activate
```

El prompt cambiará a `(venv)` indicando que está activo.

### 4. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 5. Ejecutar la aplicación

```bash
python main.py
```

---

## Uso

1. Al abrir por primera vez, haz clic en **⚙️ Configurar** y selecciona tu carpeta raíz de dibujos.
2. Escribe en el buscador para filtrar archivos en tiempo real.
3. Usa los botones de filtro (DWG, PDF, OUT, CARPETAS) para acotar resultados.
4. **Clic** en un resultado → abre el archivo con el programa predeterminado.
5. **⠿** (lado izquierdo) → arrastra el archivo directamente a Outlook u otra ventana.
6. **📂** (lado derecho) → abre el Explorador de Windows en la carpeta contenedora.

---

## Tipos de archivo soportados

| Extensión | Tipo |
|-----------|------|
| `.dwg` `.dxf` | Dibujo AutoCAD |
| `.f3d` | Fusion 360 |
| `.pdf` | Documentación |
| `.out` | Producción CNC |
| `.png` `.jpg` | Imágenes |

---

## Generar ejecutable (.exe)

Para distribuir la app sin necesidad de Python ni terminal, usa PyInstaller.

### 1. Instalar PyInstaller (solo una vez)

```bash
venv\Scripts\activate
pip install pyinstaller
```

### 2. Compilar

```bash
pyinstaller --noconfirm --onefile --windowed --name "BuscadorProyectos" --collect-data customtkinter --collect-data tkinterdnd2 main.py
```

El `.exe` se genera en la carpeta `dist/`. Se puede copiar a cualquier PC con Windows sin instalar nada.

> `--onefile` → un solo archivo ejecutable  
> `--windowed` → sin ventana de terminal al abrir  
> `--collect-data` → incluye los assets de customtkinter y tkinterdnd2 dentro del exe

---

## Estructura del proyecto

```
BuscadorArchivos/
├── main.py           # Aplicación principal
├── requirements.txt  # Dependencias
├── config.json       # Ruta raíz guardada (se genera automáticamente)
└── venv/             # Entorno virtual (no copiar entre PCs, recrear con pip install)
```

> **Nota:** La carpeta `venv/` no debe copiarse entre equipos. Cada PC debe ejecutar `pip install -r requirements.txt` en su propio entorno virtual.
