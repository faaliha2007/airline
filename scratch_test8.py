import urllib.request
url = "http://127.0.0.1:8000/?airline=Hawaiian&year=2026&month=4"
try:
    response = urllib.request.urlopen(url)
    html = response.read().decode('utf-8')
    if "<h1>Error</h1>" in html:
        import re
        err = re.search(r'<pre>(.*?)</pre>', html, re.DOTALL)
        if err: print("ERROR TRACE:", err.group(1).strip()[:1000])
    else:
        print("NO ERROR")
except Exception as e:
    print("FAILED:", e)
