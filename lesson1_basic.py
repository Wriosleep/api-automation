# lesson1_basic.py
# 目标：跑通「发请求 → 断言 → 汇报」的自动化脚本骨架
# 跑法：python lesson1_basic.py
#
# 心智模型：自动化 = 把「人手工做的检查」写成「程序自动做的检查」。
# 任何一个 API 检查脚本，永远只有这三块：
#   1) 发请求   —— 用 requests 把 HTTP 请求发出去
#   2) 断言     —— 检查「实际结果」是不是「预期结果」
#   3) 汇报     —— 通过/失败，打印出来
#
# 你 C / Java 的底子在这就能派上用场：
#   - assert    和 C 的 assert 一个意思，不满足直接抛异常
#   - dict      ≈ Java 的 Map / C 的结构体，key 取值
#   - 函数      def 开头，缩进代替 {}（这是 Python 和 C 最大的不同）

import requests


def check_get(base_url: str) -> None:
    """对 GET 接口做一次完整检查。"""
    # ---- 1) 发请求 ----
    # get() 返回 Response 对象，带着状态码、响应体等
    resp = requests.get(base_url, timeout=10)

    # ---- 2) 断言 ----
    # 状态码应该是 200（OK）
    assert resp.status_code == 200, f"状态码异常：{resp.status_code}"

    # .json() 把响应体里的 JSON 文本解析成 Python 的 dict（≈ Java 的 Map）
    data = resp.json()
    # httpbin.org/get 会在 JSON 里回显你请求的 url
    assert data["url"] == base_url, f"返回的 url 不对：{data.get('url')}"

    # ---- 3) 汇报 ----
    # f-string：把变量直接嵌进字符串，比 C 的 printf 直观
    # 注意：别在 Windows 控制台直接 print emoji（✅ 这类）——
    # 中国区控制台默认 GBK 编码，会报 UnicodeEncodeError。
    # 想要 emoji 就加一句 sys.stdout.reconfigure(encoding="utf-8")，
    # 或者干脆用纯 ASCII 输出，最省事、日志也稳。
    print(f"[PASS]  {base_url}  status={resp.status_code}")


# __name__ == "__main__"：只有直接运行本文件才执行下面这行，
# 被别的脚本 import 时不执行（这是 Python 的约定习惯）
if __name__ == "__main__":
    check_get("https://httpbin.org/get")
