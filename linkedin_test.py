#!/usr/bin/env python3
"""
LinkedIn Helper - busca empleos usando cookies
"""
import asyncio
from playwright.async_api import async_playwright

LI_AT = "AQEDARMvw2kA7cCfAAABnxQRdD8AAAGfOB34P00AV6h44MQzck-ce83PbNJk27qovngMPPNA-2TJANEuF5n1KTRWl62n7HyQnKt-ZYZnR3INHojdT_lIrB_40dA7Ctg9SYo1JdYpnsS7Jaxq4dvgRsVb"
JSESSIONID = "ajax:4503708286747272808"

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context()
        page = await context.new_page()

        # Go to linkedin first
        await page.goto("https://www.linkedin.com", wait_until="domcontentloaded")
        await page.wait_for_timeout(2000)
        print(f"After initial load: {page.url}")

        # Set cookies
        await context.add_cookies([
            {"name": "li_at", "value": LI_AT, "domain": ".www.linkedin.com", "path": "/"},
            {"name": "li_at", "value": LI_AT, "domain": ".linkedin.com", "path": "/"},
            {"name": "JSESSIONID", "value": '"' + JSESSIONID.replace("ajax:", "ajax:") + '"', "domain": ".www.linkedin.com", "path": "/"},
            {"name": "JSESSIONID", "value": '"' + JSESSIONID.replace("ajax:", "ajax:") + '"', "domain": ".linkedin.com", "path": "/"},
        ])

        # Reload
        await page.goto("https://www.linkedin.com/feed/", wait_until="domcontentloaded")
        await page.wait_for_timeout(3000)
        print(f"After cookies: {page.url}")

        # Try job search
        await page.goto("https://www.linkedin.com/jobs/search/?keywords=analista%20sistemas&location=Venezuela&f_WT=2", wait_until="domcontentloaded")
        await page.wait_for_timeout(5000)
        print(f"Jobs page: {page.url}")

        # Get page content
        html = await page.content()
        with open("C:\\Users\\Sistemas-new\\AppData\\Local\\Temp\\opencode\\linkedin_debug.html", "w", encoding="utf-8") as f:
            f.write(html)
        
        # Check if we're logged in
        if "feed" in page.url:
            print("Login OK!")
        elif "login" in page.url:
            print("Login FAILED - redirected to login")
        else:
            print(f"Unknown state: {page.url[:100]}")

        await browser.close()

asyncio.run(main())
