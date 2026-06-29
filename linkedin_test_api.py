#!/usr/bin/env python3
import requests

LI_AT = "AQEDARMvw2kA7cCfAAABnxQRdD8AAAGfOB34P00AV6h44MQzck-ce83PbNJk27qovngMPPNA-2TJANEuF5n1KTRWl62n7HyQnKt-ZYZnR3INHojdT_lIrB_40dA7Ctg9SYo1JdYpnsS7Jaxq4dvgRsVb"
JSESSIONID = "ajax:4503708286747272808"
csrf = JSESSIONID.replace("ajax:", "")

headers = {
    "csrf-token": csrf,
    "cookie": f"li_at={LI_AT}; JSESSIONID=\"ajax:{csrf}\"; lang=v=2&lang=es-es",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
}

# Try simple profile endpoint
url = "https://www.linkedin.com/voyager/api/me"
print("Testing /me endpoint...")
resp = requests.get(url, headers=headers, timeout=15)
print(f"Status: {resp.status_code}")
print(f"Body: {resp.text[:500]}")

# Try search with simpler parameters
print("\n---\nTesting job search...")
url2 = "https://www.linkedin.com/voyager/api/jobSearch?keywords=analista+sistemas&count=5&start=0"
resp2 = requests.get(url2, headers=headers, timeout=15)
print(f"Status: {resp2.status_code}")
print(f"Body: {resp2.text[:500]}")
