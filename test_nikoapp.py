# 真实项目用例：自己部署的 Java 服务（本机 VM，CI 连不到 → 只本地跑）。
# 也切到 core 的 client 上发请求了，只是 base 覆盖成自己的服务。

import pytest

from core.client import api_get

# 真实服务专属 base（config.py 默认是 httpbin，这里按项目覆盖）
NIKO_BASE = "http://192.168.247.129:8080"


def test_root_returns_200():
    r = api_get("/", base=NIKO_BASE)
    assert r.status_code == 200


def test_root_returns_greeting():
    r = api_get("/", base=NIKO_BASE)
    assert "Hello from Niko's server!" in r.text


# 服务对任何路径都回 200，没做 404 处理 —— 真实项目接口行为缺口。
# xfail：已知问题留档，报告显示 x 不是红 F；修复后变 xpass 提醒摘标记。
@pytest.mark.xfail(reason="服务未实现 404: 任何路径都返回200，一直缺口待修")
def test_unknown_path_returns_404():
    r = api_get("/foo", base=NIKO_BASE)
    assert r.status_code == 404
