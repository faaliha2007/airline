import urllib.request
import re

url = "http://127.0.0.1:8000/?year=2026"
try:
    response = urllib.request.urlopen(url)
    html = response.read().decode('utf-8')
    
    # Extract JSON data from script tags
    pie_match = re.search(r'<script id="pieData" type="application/json">(.*?)</script>', html, re.DOTALL)
    trend_match = re.search(r'<script id="trendData" type="application/json">(.*?)</script>', html, re.DOTALL)
    mixed_match = re.search(r'<script id="mixedData" type="application/json">(.*?)</script>', html, re.DOTALL)
    
    print("PIE DATA:", pie_match.group(1) if pie_match else "NOT FOUND")
    print("TREND DATA:", trend_match.group(1) if trend_match else "NOT FOUND")
    print("MIXED DATA:", mixed_match.group(1) if mixed_match else "NOT FOUND")
    
except Exception as e:
    print(f"Error fetching: {e}")
    if hasattr(e, 'read'):
        print(e.read().decode('utf-8'))
