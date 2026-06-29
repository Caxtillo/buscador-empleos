#!/usr/bin/env python3
"""
Job Search CLI - Busca ofertas de trabajo desde la terminal
Usa python-jobspy para buscar en LinkedIn, Indeed y más.
"""

import sys
import json
import argparse
from datetime import datetime, timezone
from jobspy import scrape_jobs

def search_jobs(search_term, location, site, remote=False, country="venezuela"):
    print(f"  Buscando: '{search_term}' en {location}")
    print(f"  Sitios: {site} | Remoto: {remote}")
    print("-" * 70)

    sites = site.split(",") if site else ["linkedin", "indeed"]

    try:
        jobs = scrape_jobs(
            site_name=sites,
            search_term=search_term,
            location=location,
            is_remote=remote,
            country_indeed=country,
            results_wanted=20,
            hyperlinks=True,
        )
    except Exception as e:
        print(f"  Error al buscar: {e}")
        return

    if jobs.empty:
        print("  No se encontraron ofertas.")
        return

    print(f"\n  Se encontraron {len(jobs)} ofertas:\n")

    for idx, row in jobs.iterrows():
        print(f"  [{idx+1}] {row.get('title', 'N/A')}")
        print(f"       Empresa: {row.get('company', 'N/A')}")
        print(f"       Ubicación: {row.get('location', 'N/A')}")
        print(f"       Sitio: {row.get('site', 'N/A')}")
        salary = row.get("salary_source", "")
        if salary:
            print(f"       Salario: {salary}")
        print(f"       URL: {row.get('job_url', 'N/A')}")
        print(f"       Publicado: {row.get('date_posted', 'N/A')}")
        print()

def main():
    parser = argparse.ArgumentParser(
        description="Busca ofertas de trabajo desde la terminal",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ejemplos:
  python buscar_trabajo.py --buscar "analista sistemas" --lugar "Venezuela"
  python buscar_trabajo.py --buscar "soporte tecnico" --remoto
  python buscar_trabajo.py --buscar "ingeniero sistemas" --sitio linkedin --horas 48
        """
    )
    parser.add_argument("--buscar", "-b", default="analista sistemas",
                        help="Término de búsqueda (ej: 'analista sistemas', 'soporte tecnico')")
    parser.add_argument("--lugar", "-l", default="Venezuela",
                        help="Ubicación (ej: 'Venezuela', 'Maturín')")
    parser.add_argument("--sitio", "-s", default="linkedin,indeed",
                        help="Plataformas separadas por coma: linkedin,indeed,glassdoor")
    parser.add_argument("--remoto", "-r", action="store_true",
                        help="Solo empleos remotos")
    parser.add_argument("--pais", "-p", default="venezuela",
                        help="País para Indeed (default: venezuela)")

    args = parser.parse_args()

    print("\n" + "=" * 70)
    print("  BUSCADOR DE EMPLEO - Terminal")
    print("=" * 70)
    print()

    search_jobs(args.buscar, args.lugar, args.sitio, args.remoto, args.pais)

if __name__ == "__main__":
    main()
