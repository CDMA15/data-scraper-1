# Data Scraper Project - Knowledge Base

## Project Overview
This project is an object-oriented, scalable, functional, and robust data extraction tool built with Python, adhering to SOLID principles. The architecture allows scaling to multiple URLs and storing settings via `.env`. All logs, designs, and decisions are documented here for future reference.

## Architecture Details
- **Environment**: Managed using `python-dotenv` with a `.env` file for configurations, user credentials, and output locations.
- **CLI Entrypoint**: `main.py` using standard `argparse` module to support varied module executions like `python main.py <module> --param1 --param2`.
- **Core (`src/core`)**: Handles global settings, logging configuration, and environment variable initialization (`config.py`).
- **Extractors (`src/extractors`)**: Contains web scraping logic for diverse sources. All extractors inherit from a common abstract `BaseExtractor` class.
- **Models (`src/models`)**: Data schema definitions using Python dataclasses to enforce a unified structure before exporting.
- **Utils (`src/utils`)**: Components like data exporters (`exporter.py`) to save contents into dynamic date-grouped folders (JSON or MS Excel formats).

## Data Storage Strategy
- Data is persistently saved within the `datos/` directory.
- For each extraction module (e.g., `top-empresas`, `detail-pages`), a subfolder is generated.
- The output files will be timestamped to maintain an unalterable historical ledger of extraction operations without any destructive overwrites.
- We rely on `pandas` and `openpyxl` to process, normalize, and export data to standard Excel (`.xlsx`) formatted files.

## Execution Example
```bash
python main.py top-empresas
```
