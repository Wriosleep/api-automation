"""报告层 + 公共配置（conftest.py）。

pytest 启动时自动加载本文件，里面定义的 fixture 所有测试文件都能直接用。
现在放的是共享的 base_url fixture；以后 Allure 装饰器、登录/建数据/清理这类
公共前置后置（setup/teardown）也都堆在这层。
"""
import pytest

from core.config import BASE_URL


@pytest.fixture
def base_url():
    """给需要 base 的用例用：返回当前环境的 BASE_URL。"""
    return BASE_URL
