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

        # Set cookies
        await context.add_cookies([
            {"name": "li_at", "value": LI_AT, "domain": ".www.linkedin.com", "path": "/"},
            {"name": "li_at", "value": LI_AT, "domain": ".linkedin.com", "path": "/"},
            {"name": "JSESSIONID", "value": '"ajax:4503708286747272808"', "domain": ".www.linkedin.com", "path": "/"},
            {"name": "JSESSIONID", "value": '"ajax:4503708286747272808"', "domain": ".linkedin.com", "path": "/"},
        ])

        # Go to feed first
        await page.goto("https://www.linkedin.com/feed/", wait_until="commit", timeout=15000)
        await page.wait_for_timeout(3000)
        print(f"Feed: {page.url}")

        # Navigate using evaluate (like a real client-side navigation)
        await page.evaluate("window.location.href = 'https://www.linkedin.com/jobs/search/?keywords=analista%20sistemas'")
        await page.wait_for_timeout(5000)
        print(f"Jobs via eval: {page.url}")

        # Check what page we're on
        body_text = await page.inner_text("body")
        print(f"\nPage content preview:\n{body_text[:800]}")

        await browser.close()

asyncio.run(main())
