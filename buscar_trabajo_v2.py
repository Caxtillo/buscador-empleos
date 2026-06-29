#!/usr/bin/env python3
"""
Job Scraper usando Playwright - Busca en Computrabajo, Indeed y LinkedIn
"""

import asyncio
import sys
from playwright.async_api import async_playwright

async def search_computrabajo(search_term):
    url = f"https://ve.computrabajo.com/trabajo-de-{search_term.replace(' ', '-')}"
    print(f"  Computrabajo: buscando '{search_term}'...")

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        try:
            await page.goto(url, timeout=30000, wait_until="domcontentloaded")
            await page.wait_for_timeout(3000)

            jobs = await page.query_selector_all(".js-o-link")
            titles = []
            for job in jobs[:10]:
                t = await job.inner_text()
                if t.strip():
                    titles.append(t.strip())

            if titles:
                print(f"\n  Resultados Computrabajo ({len(titles)}):")
                for i, t in enumerate(titles, 1):
                    print(f"    [{i}] {t}")
            else:
                print("  Sin resultados en Computrabajo")
        except Exception as e:
            print(f"  Error Computrabajo: {e}")
        finally:
            await browser.close()

async def search_indeed(search_term, location):
    query = search_term.replace(" ", "+")
    loc = location.replace(" ", "+")
    url = f"https://ve.indeed.com/jobs?q={query}&l={loc}"
    print(f"  Indeed: buscando '{search_term}' en '{location}'...")

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        try:
            await page.goto(url, timeout=30000, wait_until="domcontentloaded")
            await page.wait_for_timeout(3000)

            titles = await page.query_selector_all("h2.jobTitle a")
            companies = await page.query_selector_all("[data-testid='inlineHeader-companyName']")
            locations = await page.query_selector_all("[data-testid='text-location']")

            results = []
            for i in range(min(len(titles), 10)):
                t = await titles[i].inner_text()
                c = await companies[i].inner_text() if i < len(companies) else ""
                l = await locations[i].inner_text() if i < len(locations) else ""
                results.append((t.strip(), c.strip(), l.strip()))

            if results:
                print(f"\n  Resultados Indeed ({len(results)}):")
                for i, (t, c, l) in enumerate(results, 1):
                    print(f"    [{i}] {t}")
                    print(f"         {c} - {l}")
            else:
                print("  Sin resultados en Indeed")
        except Exception as e:
            print(f"  Error Indeed: {e}")
        finally:
            await browser.close()

async def search_linkedin(search_term, location):
    query = search_term.replace(" ", "%20")
    loc = location.replace(" ", "%20")
    url = f"https://www.linkedin.com/jobs/search?keywords={query}&location={loc}"
    print(f"  LinkedIn: buscando '{search_term}'...")

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        try:
            await page.goto(url, timeout=30000, wait_until="domcontentloaded")
            await page.wait_for_timeout(5000)

            titles = await page.query_selector_all(".job-card-list__title")
            results = []
            for t in titles[:10]:
                text = await t.inner_text()
                results.append(text.strip())

            if results:
                print(f"\n  Resultados LinkedIn ({len(results)}):")
                for i, t in enumerate(results, 1):
                    print(f"    [{i}] {t}")
            else:
                print("  Sin resultados en LinkedIn")
        except Exception as e:
            print(f"  Error LinkedIn: {e}")
        finally:
            await browser.close()

async def main():
    args = sys.argv[1:]
    search_term = "analista sistemas"
    location = "Venezuela"
    sites = "all"

    for i, arg in enumerate(args):
        if arg in ("--buscar", "-b") and i+1 < len(args):
            search_term = args[i+1]
        elif arg in ("--lugar", "-l") and i+1 < len(args):
            location = args[i+1]
        elif arg in ("--sitio", "-s") and i+1 < len(args):
            sites = args[i+1]

    print("\n" + "=" * 70)
    print("  BUSCADOR DE EMPLEO v2 - Playwright")
    print("=" * 70)
    print(f"  Búsqueda: '{search_term}' en '{location}'")
    print(f"  Sitios: {sites}")
    print("-" * 70)

    if sites in ("all", "computrabajo"):
        await search_computrabajo(search_term)
        print()

    if sites in ("all", "indeed"):
        await search_indeed(search_term, location)
        print()

    if sites in ("all", "linkedin"):
        await search_linkedin(search_term, location)
        print()

    print("=" * 70)
    print("  Para postularte, abre los links en tu navegador.")
    print("=" * 70)

if __name__ == "__main__":
    asyncio.run(main())
