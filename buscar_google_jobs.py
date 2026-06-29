#!/usr/bin/env python3
"""
Job Finder - Busca empleos vía Google Search
"""
import requests
import re
import sys
from urllib.parse import quote

def search_google_jobs(query, location, remote=False):
    """Search Google for job listings"""
    
    keywords = f"{query} {location} trabajo"
    if remote:
        keywords += " remoto"
    
    url = f"https://www.google.com/search?q={quote(keywords)}&hl=es"
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept-Language": "es-ES,es;q=0.9",
    }
    
    try:
        resp = requests.get(url, headers=headers, timeout=15)
        if resp.status_code != 200:
            print(f"  Google Error: {resp.status_code}")
            return []
        
        html = resp.text
        
        # Extract job-related results
        # Google Jobs results are in specific containers
        jobs = []
        
        # Look for links with job titles
        link_pattern = re.compile(r'<a[^>]*href="(https?://[^"]*)"[^>]*>(?:<h3[^>]*>)?([^<]+(?:empleo|trabajo|analista|soporte|ingeniero|sistemas)[^<]*)</a>', re.IGNORECASE)
        links = link_pattern.findall(html)
        
        seen = set()
        for href, title in links:
            title = title.strip()
            if title and len(title) > 10 and title not in seen:
                seen.add(title)
                jobs.append({"title": title, "link": href})
        
        # Also try Google Jobs specific format
        job_pattern = re.compile(r'<div[^>]*class="[^"]*PxK2Jd[^"]*"[^>]*>(.*?)</div>', re.DOTALL)
        job_matches = job_pattern.findall(html)
        
        # Also check for job posting schema
        schema_pattern = re.compile(r'"title":"([^"]+)"[^}]*"hiringOrganization"\s*:\s*{\s*"name"\s*:\s*"([^"]+)"', re.DOTALL)
        schema_jobs = schema_pattern.findall(html)
        for title, company in schema_jobs:
            jobs.append({"title": title, "company": company, "link": ""})
        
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
    print("  BUSCADOR DE EMPLEO - Google Jobs")
    print("=" * 70)
    print(f"  Búsqueda: {query} | Ubicación: {location}")
    print("-" * 70)
    
    jobs = search_google_jobs(query, location, remote)
    
    if jobs:
        unique = {}
        for j in jobs:
            t = j.get("title", "")
            if t and t not in unique:
                unique[t] = j
        
        unique_list = list(unique.values())
        print(f"\n  RESULTADOS ({len(unique_list)}):")
        print("=" * 70)
        for i, job in enumerate(unique_list[:15], 1):
            print(f"\n  [{i}] {job['title']}")
            if job.get("company"):
                print(f"      Empresa: {job['company']}")
            if job.get("link"):
                print(f"      {job['link']}")
    else:
        print("\n  No se encontraron resultados.")

if __name__ == "__main__":
    main()
