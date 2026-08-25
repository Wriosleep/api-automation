#  requests + assert + 循环
import requests
urls = [
    "https://httpbin.org/get",
    "https://httpbin.org/status/200",
    "https://httpbin.org/user-agent",
    ]

for url in urls:
    r = requests.get(url)
    assert r.status_code == 200
    print("[PASS]", url)