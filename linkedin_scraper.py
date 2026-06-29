#!/usr/bin/env python3
"""
LinkedIn Job Search - Usa Playwright para login y extraer datos
"""
import asyncio
import json
from playwright.async_api import async_playwright

LI_AT = "AQEDARMvw2kA7cCfAAABnxQRdD8AAAGfOB34P00AV6h44MQzck-ce83PbNJk27qovngMPPNA-2TJANEuF5n1KTRWl62n7HyQnKt-ZYZnR3INHojdT_lIrB_40dA7Ctg9SYo1JdYpnsS7Jaxq4dvgRsVb"
JSESSIONID = "ajax:4503708286747272808"

async def main():
    print("\n" + "=" * 70)
    print("  LINKEDIN JOB SEARCH")
    print("=" * 70)

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(
            viewport={"width": 1280, "height": 800},
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
        page = await context.new_page()

        # Set cookies
        await context.add_cookies([
            {"name": "li_at", "value": LI_AT, "domain": ".www.linkedin.com", "path": "/"},
            {"name": "li_at", "value": LI_AT, "domain": ".linkedin.com", "path": "/"},
            {"name": "JSESSIONID", "value": f'"ajax:{JSESSIONID}"', "domain": ".www.linkedin.com", "path": "/"},
            {"name": "JSESSIONID", "value": f'"ajax:{JSESSIONID}"', "domain": ".linkedin.com", "path": "/"},
        ])

        # Go directly to jobs search page
        print("\n[1] Cargando página de empleos...")
        
        for attempt in range(3):
            try:
                await page.goto(
                    "https://www.linkedin.com/jobs/search/?keywords=analista%20sistemas&location=Venezuela&f_WT=2",
                    wait_until="domcontentloaded",
                    timeout=15000
                )
                break
            except Exception as e:
                print(f"  Intento {attempt+1}: redirect error, reintentando...")
                await page.wait_for_timeout(2000)
        
        await page.wait_for_timeout(5000)
        print(f"  URL actual: {page.url[:100]}")

        if "login" in page.url.lower():
            print("  No se pudo autenticar. Cookies posiblemente expiradas.")
            await browser.close()
            return

        # Try scraping job results
        print("\n[2] Extrayendo ofertas de empleo...")
        
        # Method 1: Intercept API responses
        api_responses = []
        
        async def handle_response(response):
            if "voyager/api" in response.url and "job" in response.url.lower():
                try:
                    body = await response.json()
                    api_responses.append({"url": response.url, "data": body})
                except:
                    pass
        
        page.on("response", handle_response)
        
        # Reload to capture API calls
        await page.reload(wait_until="domcontentloaded")
        await page.wait_for_timeout(5000)
        
        # Method 2: Scrape DOM
        jobs_data = []
        
        # Try various selectors for job cards
        selectors = [
            ".job-card-container",
            ".jobs-search-results__list-item",
            "[data-job-id]",
            ".job-search-card",
            "li[data-occludable-job-id]",
        ]
        
        for selector in selectors:
            cards = await page.query_selector_all(selector)
            if cards:
                print(f"  Selector '{selector}': {len(cards)} elementos")
                for card in cards[:15]:
                    try:
                        title = await card.inner_text()
                        job_id = await card.get_attribute("data-job-id") or await card.get_attribute("data-occludable-job-id")
                        jobs_data.append({"title": title.strip()[:100], "id": job_id})
                    except:
                        pass
        
        # Method 3: Try extracting via JavaScript
        job_info = await page.evaluate("""
            () => {
                const jobs = [];
                const cards = document.querySelectorAll('[data-job-id], .job-card-container, li[data-occludable-job-id]');
                cards.forEach(card => {
                    const titleEl = card.querySelector('.job-card-list__title, .job-title, h3, a[data-anonymize="job-title"]');
                    const companyEl = card.querySelector('.job-card-container__company-name, .job-card-search__company-name');
                    const title = titleEl ? titleEl.innerText.trim() : '';
                    const company = companyEl ? companyEl.innerText.trim() : '';
                    const link = titleEl ? titleEl.href || '' : '';
                    if (title) jobs.push({title, company, link});
                });
                return jobs.slice(0, 20);
            }
        """)
        
        if job_info:
            print(f"\n  EMPLEOS ENCONTRADOS ({len(job_info)}):")
            print("=" * 70)
            for i, job in enumerate(job_info, 1):
                print(f"  [{i}] {job['title']}")
                print(f"      Empresa: {job.get('company', 'N/A')}")
                if job.get('link'):
                    print(f"      Link: {job['link']}")
                print()
        else:
            # Debug: save page HTML
            html = await page.content()
            with open("C:\\Users\\Sistemas-new\\AppData\\Local\\Temp\\opencode\\linkedin_debug.html", "w", encoding="utf-8") as f:
                f.write(html)
            print(f"  No se encontraron empleos en el DOM.")
            print(f"  HTML guardado para depuración ({len(html)} bytes)")
            
            # Check if we're on a search results page
            body = await page.inner_text("body")
            print(f"  Page body preview: {body[:300]}")
        
        # Get actual cookies from the browser session
        cookies = await context.cookies()
        for c in cookies:
            if c['name'] in ('li_at', 'JSESSIONID'):
                print(f"  Cookie {c['name']}: {c['value'][:20]}... (domain: {c['domain']})")
        
        await browser.close()

if __name__ == "__main__":
    asyncio.run(main())
