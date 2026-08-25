# 认识 requests + assert
import requests
r = requests.get("https://httpbin.org/get")
# assert 检查条件是否成立：成立就继续，不成立就报错
assert r.status_code == 200
print("状态码:", r.status_code)