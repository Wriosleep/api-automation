#a4脚本pytest化
import requests

def test_post_echo():
    r = requests.post(
        "https://httpbin.org/post",
        json={"name": "nico", "age": 22},
    )
    data = r.json()
    assert data["json"]["name"] == "nico"
    assert data["json"]["age"] == 22
    assert r.status_code == 200

# 1. 代码搬进 def test_xxx(): 函数里
# 2. 去掉 print 那些自我表扬——通过与否让 pytest 自己判断
# 一个 test_ 函数 = 一个独立用例。

#a2脚本pytest化
import requests

def test_get_returns_200():
    r = requests.get("https://httpbin.org/get")
    assert r.status_code == 200

def test_status_returns_200():
    r = requests.get("https://httpbin.org/status/200")
    assert r.status_code == 200

def test_user_agent_returns_200():
    r = requests.get("https://httpbin.org/user-agent")
    assert r.status_code == 200