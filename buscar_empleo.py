#!/usr/bin/env python3
"""
Job Search - Busca empleos en Indeed y Google Jobs
No requiere login
"""
import requests
import json
import sys
from urllib.parse import quote

def search_indeed(keywords, location="Venezuela", remote=True, limit=10):
    """Search Indeed via their public job search"""
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "es-ES,es;q=0.9",
    }
    
    q = quote(keywords)
    l = quote(location)
    url = f"https://ve.indeed.com/jobs?q={q}&l={l}"
    if remote:
        url += "&sc=0kf%3Aattr%28DSQF7%29%3B"  # Remote filter
    
    print(f"\n  [Indeed] Buscando: {keywords} en {location}...")
    
    try:
        resp = requests.get(url, headers=headers, timeout=20)
        if resp.status_code != 200:
            print(f"  Error {resp.status_code}")
            return []
        
        html = resp.text
        
        # Try to extract job data from the embedded JSON in the page
        import re
        
        jobs = []
        
        # Method 1: Parse the job cards from HTML
        # Look for script tags with job data
        script_pattern = re.compile(r'window\._initialData\s*=\s*({.*?});', re.DOTALL)
        match = script_pattern.search(html)
        
        if match:
            try:
                data = json.loads(match.group(1))
                print("  Found _initialData")
            except:
                pass
        
        # Method 2: Simple HTML parsing
        # Indeed often has job data in mosaic-provider-jobcards
        mosaic_match = re.search(r'mosaic-provider-jobcards[^>]*>(.*?)</div>\s*</div>\s*</div>\s*</div>', html, re.DOTALL)
        if mosaic_match:
            print("  Found mosaic-provider-jobcards")
        
        # Method 3: Extract using regex patterns on the raw HTML
        # Job titles are typically in h2 tags with specific classes
        title_pattern = re.compile(r'<h2[^>]*class="[^"]*jobTitle[^"]*"[^>]*>\s*<a[^>]*>([^<]+)</a>', re.DOTALL)
        titles = title_pattern.findall(html)
        
        # Company names
        company_pattern = re.compile(r'data-testid="inlineHeader-companyName"[^>]*>([^<]+)<')
        companies = company_pattern.findall(html)
        
        # Links
        link_pattern = re.compile(r'<h2[^>]*class="[^"]*jobTitle[^"]*"[^>]*>\s*<a[^>]*href="(/company[^"]*|/pagead/[^"]*|/rc/[^"]*)"', re.DOTALL)
        links = link_pattern.findall(html)
        
        # Location
        location_pattern = re.compile(r'data-testid="text-location"[^>]*>([^<]+)<')
        locations = location_pattern.findall(html)
        
        for i in range(min(len(titles), limit)):
            jobs.append({
                "title": titles[i].strip(),
                "company": companies[i].strip() if i < len(companies) else "N/A",
                "location": locations[i].strip() if i < len(locations) else "N/A",
                "link": f"https://ve.indeed.com{links[i]}" if i < len(links) else "",
            })
        
        if not jobs:
            # Debug: save HTML
            with open("C:\\Users\\Sistemas-new\\AppData\\Local\\Temp\\opencode\\indeed_debug.html", "w", encoding="utf-8") as f:
                f.write(html)
            print(f"  No se pudieron extraer empleos. HTML guardado.")
            # Print some HTML to debug
            for match in re.finditer(r'<h2[^>]*>(.*?)</h2>', html, re.DOTALL)[:5]:
                print(f"  h2: {match.group(1)[:100]}")
        
        return jobs
        
    except Exception as e:
        print(f"  Error: {e}")
        return []


def main():
    args = sys.argv[1:]
    query = "analista sistemas"
    location = "Venezuela"
    remote = False
    
    for i, arg in enumerate(args):
        if arg in ("-b", "--buscar") and i+1 < len(args):
            query = args[i+1]
        elif arg in ("-l", "--lugar") and i+1 < len(args):
            location = args[i+1]
        elif arg in ("-r", "--remoto"):
            remote = True
    
    print("\n" + "=" * 70)
    print("  BUSCADOR DE EMPLEO - Indeed")
    print("=" * 70)
    print(f"  Búsqueda: {query} | Ubicación: {location} | Remoto: {remote}")
    print("-" * 70)
    
    jobs = search_indeed(query, location, remote)
    
    if jobs:
        print(f"\n  EMPLEOS ENCONTRADOS ({len(jobs)}):")
        print("=" * 70)
        for i, job in enumerate(jobs, 1):
            print(f"\n  [{i}] {job['title']}")
            print(f"      {job['company']} - {job['location']}")
            if job['link']:
                print(f"      {job['link']}")
    else:
        print("\n  No se encontraron empleos.")
    
    print("\n" + "=" * 70)
    
if __name__ == "__main__":
    main()
