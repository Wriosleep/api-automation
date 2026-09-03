"""底层封装层：唯一的发请求入口。

case 层（test_*.py）再也不写 requests.get() 了——所有发请求都走这里。
好处：
  1. 统一拼 BASE_URL、统一超时：改一处全项目生效
  2. 以后想加鉴权 header / 打印日志 / 埋点，只改这一层
  3. 用例层只剩"业务断言"，一眼能看懂在测什么
"""
import requests
from .config import BASE_URL, TIMEOUT


def _build_url(base, path):
    """path 给完整 URL（http开头）就原样用；给路径（如 /get）就拼到 base 后面。"""
    if path.startswith("http://") or path.startswith("https://"):
        return path
    return base.rstrip("/") + "/" + path.lstrip("/")


def api_get(path, params=None, headers=None, base=BASE_URL, timeout=TIMEOUT):
    url = _build_url(base, path)
    print(f"[GET] {url}")
    return requests.get(url, params=params, headers=headers, timeout=timeout)


def api_post(path, json=None, data=None, headers=None, base=BASE_URL, timeout=TIMEOUT):
    url = _build_url(base, path)
    print(f"[POST] {url}")
    return requests.post(url, json=json, data=data, headers=headers, timeout=timeout)
