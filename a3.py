#  r.json() 阶段——把响应体解析成 dict 取值
import requests
r = requests.get("https://httpbin.org/get")
data = r.json()
assert data["url"] == "https://httpbin.org/get"
#  一个 HTTP 请求，骨架是四段：
# 请求行    POST /get HTTP/1.1
# 请求头    User-Agent: python-requests/2.32.3
#           Accept: */*
# 空行
# 请求体    （GET 常为空，POST 才带数据）

# http请求头常见字段：
# - User-Agent —— 你是谁、用什么工具发的（浏览器会写 Mozilla/5.0 ...
# Chrome/135，Python 的 requests 写 python-requests/2.32.3）
# - Host —— 发给哪个服务器
# - Accept —— 我想要什么格式的响应
# - Content-Type —— 我带的货是什么格式（POST 时才有）
assert data["headers"]["User-Agent"] == "python-requests/2.32.3"
print(type(data))
print(data["url"])
print(data["headers"]["User-Agent"])

#  requests.get(url)   ← 拿着 URL 去找服务器
#        ↓
#  服务器收到请求，处理
#        ↓
#  返回一个响应（里面装着你想要的 JSON）
#        ↓
#  r.json()  ← 从【响应体】里解析数据

#请求 = 你问服务器要东西，响应 = 服务器给你的东西。接口测试抓的是响应。 这一点是接口测试的地基——之后做
# POST、做断言、做业务校验，全都在"抓响应"这件事上打转。