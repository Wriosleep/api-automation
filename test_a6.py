# 参数化的思路是：
# 测试逻辑只写一份，数据单独抽出来，
# 一份逻辑 × 多组数据 = 多个用例。

import requests
import pytest
import json

# 装饰器 -- 给下面的函数贴标签
urls = json.load(open("urls.json"))
@pytest.mark.parametrize("url", urls)
def test_get_returns_200(url):
    r = requests.get(url)
    assert r.status_code == 200, f"{url} 返回了 {r.status_code}"

#  发请求(GET/POST) → 抓响应 → 解析取值 → 断言
#       ↓ 升级
#  pytest 用例（一个函数一个用例，独立报告）
#       ↓ 升级
#  参数化数据驱动（一份逻辑 × 多组数据）

#  python -m pip install pytest-html
#  python -m pytest test_a6.py --html=report.html
#  start report.html
#  网页显示报告，可升级为Allure报告，Allure报告更好看，功能更强大。
