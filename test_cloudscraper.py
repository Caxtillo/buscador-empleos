import cloudscraper

scraper = cloudscraper.create_scraper()

# Try Indeed
print("Testing Indeed...")
try:
    resp = scraper.get(
        "https://ve.indeed.com/jobs?q=soporte+tecnico&l=Venezuela",
        timeout=20,
        headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
    )
    print(f"Status: {resp.status_code}")
    print(f"Length: {len(resp.text)}")
    if resp.status_code == 200:
        import re
        titles = re.findall(r'<h2[^>]*class="[^"]*jobTitle[^"]*"[^>]*>\s*<a[^>]*>([^<]+)</a>', resp.text)
        print(f"Jobs found: {len(titles)}")
        for t in titles[:5]:
            print(f"  - {t.strip()}")
    else:
        print(f"Body: {resp.text[:200]}")
except Exception as e:
    print(f"Error: {e}")
