import urllib.request
import re

url = "http://127.0.0.1:8000/?year=2026"
try:
    response = urllib.request.urlopen(url)
    html = response.read().decode('utf-8')
    
    # Extract KPI data
    kpis = re.findall(r'<p class="value.*?>(.*?)</p>', html, re.DOTALL)
    print("KPIS:", [k.strip() for k in kpis])
except Exception as e:
    print("Error:", e)
