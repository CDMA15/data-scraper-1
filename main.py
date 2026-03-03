import argparse
import sys
from src.core.config import setup_logger
from src.extractors.yahoo_finance import YahooFinanceExtractor
from src.utils.exporter import DataExporter

logger = setup_logger("main")

def main():
    parser = argparse.ArgumentParser(description="Web Scraper CLI")
    subparsers = parser.add_subparsers(dest="command", required=True, help="Módulos disponibles")

    # Command: top-empresas
    top_parser = subparsers.add_parser("top-empresas", help="Extraer el top de empresas trending")
    top_parser.add_argument("--details", action="store_true", help="Extrae también información detallada para cada empresa")
    top_parser.add_argument("--format", choices=["excel", "json"], default="excel", help="Formato de exportación (default: excel)")

    args = parser.parse_args()

    if args.command == "top-empresas":
        logger.info("Iniciando extracción de top-empresas...")
        extractor = YahooFinanceExtractor()
        trending_list = extractor.extract_trending()
        
        if not trending_list:
            logger.error("No se encontraron empresas.")
            sys.exit(1)
            
        export_data = []

        if args.details:
            logger.info("Extrayendo detalles para cada empresa individualmente...")
            for stock in trending_list:
                try:
                    detail = extractor.extract_details(stock.symbol)
                    merged = {**stock.to_dict(), **detail.to_dict()}
                    export_data.append(merged)
                except Exception as e:
                    logger.error(f"Error extrayendo detalles de {stock.symbol}: {e}")
            module_name = "top_empresas_detalles"
        else:
            export_data = [stock.to_dict() for stock in trending_list]
            module_name = "top_empresas"

        # Exporter layer
        if args.format == "excel":
            DataExporter.to_excel(export_data, module_name)
        elif args.format == "json":
            DataExporter.to_json(export_data, module_name)
            
        logger.info("Proceso completado exitosamente.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        logger.warning("Proceso interrumpido por el usuario.")
        sys.exit(1)
    except Exception as e:
        logger.error(f"Ocurrió un error inesperado: {e}")
        sys.exit(1)
