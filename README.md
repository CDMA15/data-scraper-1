# Data Scraper Project 🕷️

Proyecto estructurado en Python para la extracción de datos desde sistemas web, implementando programación orientada a objetos (POO), principios SOLID, y un diseño escalable y robusto.

## 🚀 Características

- **Diseño Modular y POO:** Fácil inserción de nuevos extractores (scrapers) de diferentes páginas.
- **Configuraciones de Entorno:** Integración con `.env` para gestionar parámetros sensibles sin exponerlos en código duro.
- **CLI (Línea de Comandos):** Ejecutable desde terminal usando argumentos dinámicos mediante `argparse`.
- **Exportación Automática:** Los datos se guardan en la carpeta `datos/`, separados por submódulos (ej. `datos/top_empresas`) y agrupados por fecha (Timestamp) para evitar sobreescribir información previa.
- **Soporte de Formatos:** JSON y Excel (`.xlsx`), según los estándares de la industria del manejo de datos.

## 📁 Estructura del Proyecto
```
.
├── datos/                  # Carpeta de exportación de los datasets (creada automáticamente al correr el script)
├── src/                    
│   ├── core/               # Configuraciones globales y variables de entorno (.env settings)
│   ├── extractors/         # Lógica de extracción de datos (Scrapers específicos que heredan de clase abstracta)
│   ├── models/             # Modelos de datos estructurados usando Dataclasses en Python (StockTrending, StockDetail)
│   └── utils/              # Exportador a JSON y Pandas Excel handling
├── main.py                 # Punto de entrada de la Línea de Comandos
├── .env.example            # Plantilla para tus las variables de entorno
├── requirements.txt        # Dependencias de librerías en Python
├── gemini.md               # Archivo de conocimientos sobre este proyecto (Agent AI Docs)
└── README.md               # Este archivo de documentación
```

## ⚙️ Configuración del Entorno de Desarrollo

1. Abre una terminal y colócate en el directorio raíz del proyecto:
   ```bash
   cd /opt/uab/data-scraper
   ```
2. Crea un entorno virtual (`venv`):
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
3. Instala las dependencias necesarias:
   ```bash
   pip install -r requirements.txt
   ```
4. Genera el `.env`. Copia la plantilla base que viene incluida y renombrara a `.env`:
   ```bash
   cp .env.example .env
   ```

## 🛠️ Modos de Uso

Desde la línea de comandos, utiliza `python main.py` más el comando del módulo a extraer (en este caso el base llamado `top-empresas`).

### Ejemplo 1: Extraer la tabla principal en Excel
Este modo consulta la página Trending de Yahoo y descarga la información macro (Symbol, Name, Price, Change %, Volume...).

```bash
python main.py top-empresas
```
Verás que se guardará dentro de `datos/top_empresas/top_empresas_YYMMDD_HHMMSS.xlsx`.

### Ejemplo 2: Habilitar Extracción Profunda (Link a Link)
Si añades `--details`, el sistema no sólo leerá la tabla principal sino que iterará cada link de "Symbol" para recolectar información granular. Extrayendo los detalles "Open, Bid, Ask, Beta, Earnings Date, etc" para guardarlos en conjunto.

```bash
python main.py top-empresas --details
```

### Ejemplo 3: Exportar en formato JSON (Alternativo a Excel)
Puedes enviar un argumento de bandera si necesitas ingerir el dato crudo a través de JSON:

```bash
python main.py top-empresas --format json
```
