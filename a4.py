import requests
r = requests.post(
    "https://httpbin.org/post",
    json={"name": "nico", "age": 22},
)
data = r.json()
assert data["json"]["name"] == "nico"
assert data["json"]["age"] == 22
assert r.status_code == 200
print(data["json"])
print(r.status_code)

# 接口测试的完整地基：
# 发请求（GET/POST） → 抓响应 → r.json() 解析 → 沿 key 挖值 → 断言实际=期望
# 从"看状态码"到"校验返回内容"到"发数据验证回显"