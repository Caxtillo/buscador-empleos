#!/usr/bin/env python3
import asyncio
import re
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        await page.goto("https://ve.computrabajo.com/trabajo-de-soporte-tecnico", timeout=30000, wait_until="domcontentloaded")
        await page.wait_for_timeout(5000)
        print("URL:", page.url)

        # Get page title
        title = await page.title()
        print("Title:", title)

        # Take a screenshot for debugging
        # Find all job card elements
        jobs = await page.query_selector_all("[class*='Oferta']")
        print(f"Found {len(jobs)} elements with class containing 'Oferta'")

        # Try finding links with job titles
        links = await page.query_selector_all("a[href*='oferta']")
        print(f"Found {len(links)} links with 'oferta' in href")
        for link in links[:5]:
            text = await link.inner_text()
            href = await link.get_attribute("href")
            print(f"  [{text.strip()[:80]}] -> {href}")

        # Try generic job title selectors
        for selector in ["h2 a", "h3 a", ".tOferta", ".js-o-link", "[class*='title'] a", "[class*='Title'] a"]:
            elems = await page.query_selector_all(selector)
            if elems:
                print(f"\nSelector '{selector}': {len(elems)} elements")
                for e in elems[:3]:
                    t = await e.inner_text()
                    print(f"  {t.strip()[:80]}")

        # Also check if we're on correct page
        body_text = await page.inner_text("body")
        print(f"\nBody text length: {len(body_text)}")
        print("First 500 chars:", body_text[:500])

        await browser.close()

asyncio.run(main())
