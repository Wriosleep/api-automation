import requests
# 1. BASE 常量——接口地址抽出来放顶部，换环境（开发/测试/生产）只改一行。
# 真实项目这是基本素养
BASE = "http://192.168.247.129:8080"

def test_root_returns_200():
    r = requests.get(BASE + "/")
    assert r.status_code == 200

def test_root_returns_greeting():
    r = requests.get(BASE + "/")
    assert "Hello from Niko's server!" in r.text
# 2. r.text 不是 r.json()
# httpbin 回 JSON 用 r.json()；
# nikoapp回的是纯文本，用 r.text拿原始字符串。
# 响应是什么格式，就用什么方式取——具体问题具体分析。
# 这也是"摸清接口行为"的一部分。
#def test_unknown_returns_404():
#    r = requests.get(BASE + "/foo")
#    assert r.status_code == 4041

# HelloServer 对任何路径都回 200，没做 404 处理。
# 这在真实项目里就是"接口行为缺口"。而这就是接口测试最值钱的地方：
# 测试的职责就是把这些缺口抓住、记录下来。

#失败怎么处置。真实测试里，失败先归三类，别急着改：
#  1. 测试自己错——期望值写错、请求写错 → 改测试
#  2. 被测系统错——行为不符合规范/需求 → 报缺陷给开发
#  3. 说不清——需求文档模糊 → 问开发，别自己猜

import pytest
@pytest.mark.xfail(reason="服务未实现 404: 任何路径都返回200，一直缺口待修")
def test_unknown_path_returns_404():
    r = requests.get(BASE + "/foo")
    assert r.status_code == 404