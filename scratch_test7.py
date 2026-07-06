import urllib.request
import urllib.parse
from itertools import product

urls = []
for year in ["", "2026", "2004"]:
    for month in ["", "4", "12"]:
        for airline in ["", "American Eagle", "Hawaiian"]:
            query = urllib.parse.urlencode({
                "year": year,
                "month": month,
                "airline": airline
            })
            urls.append(f"http://127.0.0.1:8000/?{query}")

failed = 0
for url in urls:
    try:
        response = urllib.request.urlopen(url)
        html = response.read().decode('utf-8')
        if "<h1>Error</h1>" in html:
            failed += 1
            print(f"FAILED: {url}")
            # print snippet of error
            import re
            err = re.search(r'<pre>(.*?)</pre>', html, re.DOTALL)
            if err: print(err.group(1).strip()[:200])
    except urllib.error.HTTPError as e:
        failed += 1
        print(f"HTTPError: {url} -> {e.code}")

print(f"Tested {len(urls)} combinations. Failed: {failed}")
