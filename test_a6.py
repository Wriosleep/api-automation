# 数据驱动：一份逻辑 × 多组数据 = 多个用例。
# 数据放在 data/urls.json（数据层），用 Path 锚定——换目录跑也不会找不到。

import json
from pathlib import Path

import pytest

from core.client import api_get

# __file__ 是本文件所在目录（项目根），data/ 从其下取
DATA = Path(__file__).parent / "data" / "urls.json"
urls = json.load(open(DATA, encoding="utf-8"))


@pytest.mark.parametrize("url", urls)
def test_get_returns_200(url):
    r = api_get(url)
    assert r.status_code == 200, f"{url} 返回了 {r.status_code}"


# 加用例 = 往 data/urls.json 加一行，代码零改动。
# 这就是"数据分离"的价值：非开发也能维护测试数据。
