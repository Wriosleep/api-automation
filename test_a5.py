# 第3层 用例层：只写业务断言，不关心怎么发请求。
# 发请求交给 core/client.py；数据交给 data/；报告交给 conftest + pytest.ini。
# 对比之前：这里再也看不到 requests.get()/requests.post() 了。

from core.client import api_get, api_post

import pytest


@pytest.mark.smoke
def test_post_echo():
    r = api_post(
        "/post",
        json={"name": "nico", "age": 22},
    )
    data = r.json()
    assert data["json"]["name"] == "nico"
    assert data["json"]["age"] == 22
    assert r.status_code == 200


@pytest.mark.smoke
def test_get_returns_200():
    r = api_get("/get")
    assert r.status_code == 200


def test_status_returns_200():
    r = api_get("/status/200")
    assert r.status_code == 200


def test_user_agent_returns_200():
    r = api_get("/user-agent")
    assert r.status_code == 200


# 分层之后，每层的"变化理由"很清晰：
#   - 想换个接口地址 → 改 config.py（环境层）
#   - 想加/减用例 → 改本文件（用例层）
#   - 想给请求加鉴权/日志 → 改 client.py（封装层）
#   - 想把某组 URL 变数据 → 改 data/*.json（数据层）
