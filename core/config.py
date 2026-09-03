"""环境配置层。

同一套用例，改这一个 BASE_URL 就整体切到另一个环境（开发/测试/生产）。
也可以用环境变量 API_BASE_URL 覆盖，方便 CI 里注入不同环境。
"""
import os

BASE_URL = os.getenv("API_BASE_URL", "https://httpbin.org")
TIMEOUT = int(os.getenv("API_TIMEOUT", "10"))
