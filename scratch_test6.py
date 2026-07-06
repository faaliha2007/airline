import urllib.request

urlsToTest = [
    "http://127.0.0.1:8000/",
    "http://127.0.0.1:8000/?year=2026",
    "http://127.0.0.1:8000/?airline=American+Eagle&year=2026",
    "http://127.0.0.1:8000/?month=4"
]

for url in urlsToTest:
    try:
        response = urllib.request.urlopen(url)
        html = response.read().decode('utf-8')
        if "<h1>Error</h1>" in html:
            print(f"FAILED for {url}")
        else:
            import re
            pie = re.search(r'<script id="pieData" type="application/json">(.*?)</script>', html, re.DOTALL)
            print(f"OK for {url} -> PIE: {pie.group(1)[:30] if pie else 'NONE'}...")
    except urllib.error.HTTPError as e:
        print(f"HTTPError {e.code} for {url}")
        print(e.read().decode('utf-8'))
