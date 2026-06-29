import requests
try:
    r = requests.get("https://httpbin.org/get", timeout=10)
    print(f"Status: {r.status_code}")
    print(f"Body: {r.text[:200]}")
except Exception as e:
    print(f"Error: {e}")
