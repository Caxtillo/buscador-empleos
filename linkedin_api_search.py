#!/usr/bin/env python3
"""
LinkedIn Job Search via Voyager API
Usa cookies li_at + JSESSIONID directamente
"""
import requests
import json

LI_AT = "AQEDARMvw2kA7cCfAAABnxQRdD8AAAGfOB34P00AV6h44MQzck-ce83PbNJk27qovngMPPNA-2TJANEuF5n1KTRWl62n7HyQnKt-ZYZnR3INHojdT_lIrB_40dA7Ctg9SYo1JdYpnsS7Jaxq4dvgRsVb"
JSESSIONID = "ajax:4503708286747272808"

def search_jobs(keywords, location="", remote=False, limit=20):
    """Search jobs using LinkedIn's Voyager API"""
    
    # Extract CSRF token from JSESSIONID
    csrf_token = JSESSIONID.replace("ajax:", "")
    
    headers = {
        "accept": "application/vnd.linkedin.normalized+json+2.1",
        "accept-language": "es-ES,es;q=0.9,en;q=0.8",
        "csrf-token": csrf_token,
        "x-restli-protocol-version": "2.0.0",
        "cookie": f"li_at={LI_AT}; JSESSIONID=\"ajax:{JSESSIONID}\"; lang=v=2&lang=es-es",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    }

    # Build search query
    query_params = {
        "keywords": keywords,
        "locationUnion": "(keywords:{})".format(location) if location else "",
        "f_WT": "2" if remote else "",
        "start": 0,
        "count": limit,
    }
    
    url = "https://www.linkedin.com/voyager/api/graphql?variables=(" + \
          "start:0,origin:JOB_SEARCH_PAGE_QUERY_FLAGS,query:(FlagshipSearchJob:(" + \
          f"keywords:{keywords}" + \
          (f",locationUnion:(keywords:{location})" if location else "") + \
          ",selectedFilters:(distance:List(25)" + \
          (",workplaceType:List(2)" if remote else "") + \
          "),spellCorrectionEnabled:true),includeJobPostings:true" + \
          ")&queryId=jobsSearch"

    try:
        resp = requests.get(url, headers=headers, timeout=30)
        if resp.status_code == 200:
            data = resp.json()
            print(f"  API Response keys: {list(data.keys())}")
            return data
        else:
            print(f"  Error {resp.status_code}: {resp.text[:300]}")
            return None
    except Exception as e:
        print(f"  Error: {e}")
        return None

# Test
print("=" * 70)
print("  LINKEDIN JOB SEARCH (Voyager API)")
print("=" * 70)

result = search_jobs("analista sistemas", "Venezuela", remote=True)
if result:
    print(json.dumps(result, indent=2)[:2000])
