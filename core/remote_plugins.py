import requests, os
def fetch_plugin(url):
    os.makedirs("plugins",exist_ok=True)
    n=url.split("/")[-1]
    open("plugins/"+n,"w").write(requests.get(url).text)
    return n
