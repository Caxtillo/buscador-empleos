#!/usr/bin/env python3
"""
LinkedIn Job Assistant - Busca y aplica a empleos vía Playwright
Usa tus cookies de LinkedIn (li_at + JSESSIONID)
"""

import asyncio
import json
import sys
import os
from datetime import datetime
from playwright.async_api import async_playwright

LI_AT = "AQEDARMvw2kA7cCfAAABnxQRdD8AAAGfOB34P00AV6h44MQzck-ce83PbNJk27qovngMPPNA-2TJANEuF5n1KTRWl62n7HyQnKt-ZYZnR3INHojdT_lIrB_40dA7Ctg9SYo1JdYpnsS7Jaxq4dvgRsVb"
JSESSIONID = "ajax:4503708286747272808"

async def login_linkedin(page):
    """Set LinkedIn cookies in the browser"""
    await page.context.add_cookies([
        {
            "name": "li_at",
            "value": LI_AT,
            "domain": ".linkedin.com",
            "path": "/"
        },
        {
            "name": "JSESSIONID",
            "value": f'"{JSESSIONID}"',
            "domain": ".linkedin.com",
            "path": "/"
        }
    ])
    await page.goto("https://www.linkedin.com/feed/", wait_until="domcontentloaded")
    await page.wait_for_timeout(3000)
    return "feed" in page.url or "checkpoint" not in page.url

async def search_jobs(page, keywords, location="", remote=False):
    """Search LinkedIn jobs"""
    kw = keywords.replace(" ", "%20")
    loc = location.replace(" ", "%20") if location else ""
    
    url = f"https://www.linkedin.com/jobs/search/?keywords={kw}"
    if loc:
        url += f"&location={loc}"
    if remote:
        url += "&f_WT=2"  # Remote filter
    url += "&position=1&pageNum=0"
    
    print(f"  URL: {url}\n")
    
    await page.goto(url, wait_until="domcontentloaded")
    await page.wait_for_timeout(5000)
    
    # Wait for results to load
    try:
        await page.wait_for_selector(".job-card-container, .jobs-search-results-list", timeout=15000)
    except:
        pass
    
    # Extract job cards
    jobs = []
    cards = await page.query_selector_all(".job-card-container")
    
    for card in cards[:15]:
        try:
            title_el = await card.query_selector(".job-card-list__title, .artdeco-entity-lockup__title")
            company_el = await card.query_selector(".job-card-container__company-name, .artdeco-entity-lockup__subtitle")
            location_el = await card.query_selector(".job-card-container__metadata-wrapper, .artdeco-entity-lockup__caption")
            
            title = await title_el.inner_text() if title_el else "N/A"
            company = await company_el.inner_text() if company_el else "N/A"
            loc_text = await location_el.inner_text() if location_el else "N/A"
            
            jobs.append({
                "title": title.strip(),
                "company": company.strip(),
                "location": loc_text.strip()
            })
        except:
            continue
    
    return jobs

async def main():
    print("\n" + "=" * 70)
    print("  LINKEDIN JOB ASSISTANT")
    print("=" * 70)
    
    async with async_playwright() as p:
        # Launch with a real browser-like fingerprint
        browser = await p.chromium.launch(
            headless=True,
            args=[
                "--disable-blink-features=AutomationControlled",
                "--no-sandbox",
            ]
        )
        
        context = await browser.new_context(
            viewport={"width": 1280, "height": 800},
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
        
        page = await context.new_page()
        
        print("\n[1/3] Conectando con LinkedIn...")
        ok = await login_linkedin(page)
        
        if not ok:
            print("  Cookies expiradas o inválidas. Ve a linkedin.com y renueva.")
            await browser.close()
            return
        
        print("  Conectado!")
        
        while True:
            print("\n" + "-" * 70)
            print("  QUÉ QUIERES HACER?")
            print("  1. Buscar empleos")
            print("  2. Ver mi perfil")
            print("  3. Salir")
            print("-" * 70)
            
            opcion = input("  Opción: ").strip()
            
            if opcion == "1":
                keywords = input("  Palabras clave (ej: analista sistemas): ").strip() or "analista sistemas"
                location = input("  Ubicación (ej: Venezuela): ").strip()
                remote = input("  Solo remoto? (s/n): ").strip().lower() == "s"
                
                print(f"\n  Buscando empleos...")
                jobs = await search_jobs(page, keywords, location, remote)
                
                print(f"\n  EMPLEOS ENCONTRADOS ({len(jobs)}):")
                print("=" * 70)
                
                for i, job in enumerate(jobs, 1):
                    print(f"  [{i}] {job['title']}")
                    print(f"      {job['company']} - {job['location']}")
                    print()
                
            elif opcion == "2":
                await page.goto("https://www.linkedin.com/in/", wait_until="domcontentloaded")
                await page.wait_for_timeout(3000)
                print(f"  Perfil abierto en el navegador")
                
            elif opcion == "3":
                break
        
        await browser.close()
    
    print("\n  Hasta luego!")

if __name__ == "__main__":
    asyncio.run(main())
