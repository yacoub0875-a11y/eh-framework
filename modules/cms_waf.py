import requests
CMS={"WordPress":"/wp-login.php","Joomla":"/administrator"}
def detect_cms(u):
    return [c for c,p in CMS.items() if requests.get(u+p).status_code<500]
def detect_waf(u):
    return list(requests.get(u).headers.keys())
