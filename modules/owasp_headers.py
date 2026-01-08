import requests
HEADERS=["CSP","HSTS","X-Frame-Options"]
def check_headers(u):
    r=requests.get(u)
    return {h:("OK" if h in r.headers else "MISS") for h in HEADERS}
