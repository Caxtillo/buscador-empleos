#!/usr/bin/env python3
import asyncio
from playwright.async_api import async_playwright

LI_AT = "AQEDARMvw2kA7cCfAAABnxQRdD8AAAGfOB34P00AV6h44MQzck-ce83PbNJk27qovngMPPNA-2TJANEuF5n1KTRWl62n7HyQnKt-ZYZnR3INHojdT_lIrB_40dA7Ctg9SYo1JdYpnsS7Jaxq4dvgRsVb"
JSESSIONID = "ajax:4503708286747272808"

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context()
        page = await context.new_page()

        # Set cookies before navigation
        await context.add_cookies([
            {"name": "li_at", "value": LI_AT, "domain": ".www.linkedin.com", "path": "/"},
            {"name": "li_at", "value": LI_AT, "domain": ".linkedin.com", "path": "/"},
            {"name": "JSESSIONID", "value": '"ajax:4503708286747272808"', "domain": ".www.linkedin.com", "path": "/"},
            {"name": "JSESSIONID", "value": '"ajax:4503708286747272808"', "domain": ".linkedin.com", "path": "/"},
        ])

        # Go to feed directly
        try:
            await page.goto("https://www.linkedin.com/feed/", wait_until="commit", timeout=15000)
            await page.wait_for_timeout(3000)
            print(f"Feed URL: {page.url}")
        except Exception as e:
            print(f"Feed error: {e}")

        # Now try jobs from current page
        try:
            await page.goto("https://www.linkedin.com/jobs/search/?keywords=analista%20sistemas", wait_until="commit", timeout=15000)
            await page.wait_for_timeout(5000)
            print(f"Jobs URL: {page.url}")
            
            # Get page content for debugging
            body = await page.inner_text("body")
            print(f"Body preview: {body[:500]}")
        except Exception as e:
            print(f"Jobs error: {e}")
            # Try with networkidle
            try:
                await page.goto("https://www.linkedin.com/jobs/search/?keywords=analista+de+sistemas", wait_until="load", timeout=15000)
                await page.wait_for_timeout(5000)
                print(f"Jobs2 URL: {page.url}")
                body = await page.inner_text("body")
                print(f"Body preview: {body[:500]}")
            except Exception as e2:
                print(f"Jobs2 error: {e2}")

        await browser.close()

asyncio.run(main())
