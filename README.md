# API 接口自动化（requests + pytest）

从零到"在真实服务上写用例"，覆盖接口测试入门主干。

## 一、环境

| 项 | 值 |
|---|---|
| Python | 3.13.14（Microsoft Store 版，`C:\Users\66400\AppData\Local\Microsoft\WindowsApps\`） |
| requests | 2.32.3 |
| pytest | 9.1.1 |
| pytest-html | 4.2.0（可视化报告） |

> **坑**：本机装了三个 Python。能跑 pytest 的是 WindowsApps 那个（PATH 第一位，Code Runner 默认用它）。终端默认进 conda base（`D:\develop\miniconda3`），它**没装 pytest**。
>
> **解决**：终端先 `conda deactivate` 再跑 pytest，`python` 就回到 PATH 第一位的 WindowsApps 解释器。
>
> **排查三步**：`python --version` → `where python` → `python -m pytest`（报 No module 就是装错了解释器）。

## 二、运行

```bash
conda deactivate                      # 先退出 conda base
cd E:/2026/api-automation
python -m pytest test_a5.py           # 跑单个文件
python -m pytest test_nikoapp.py --html=report.html   # 跑完生成 HTML 报告
start report.html                     # 用浏览器打开报告
```

> pytest 文件**不能右键"运行"**（函数没被调用，只输出空结果），必须命令行跑。

## 三、文件与进度

| 文件 | 覆盖内容 | 状态 |
|---|---|---|
| `a1.py` | `requests.get()` + `assert` 状态码；读 traceback | ✅ 全绿 |
| `a2.py` | `for` 循环遍历 URL 挨个检查；assert 备注带上下文 | ✅ 全绿 |
| `a3.py` | `r.json()` 解析响应体；dict 按 key 取值；`in` 包含断言 | ✅ 全绿 |
| `a4.py` | POST + `json=` 参数发数据；回显校验 | ✅ 全绿 |
| `test_a5.py` | pytest 化：一个函数一个用例；失败报告阅读 | ✅ 全绿 |
| `test_a6.py` | `@pytest.mark.parametrize` 参数化数据驱动 | ✅ 全绿 |
| `test_nikoapp.py` | 真实项目用例：探测先行 + 断言 + xfail 留档 | ✅ 2 passed, 1 xfailed |

## 四、核心概念速查（面试能背版）

- **请求 vs 响应**：请求 = 问服务器要东西，响应 = 服务器给的。**接口测试抓的是响应。**
- **GET vs POST**：GET 是取，POST 是送。`requests.post(url, json={...})` 把 dict 转 JSON 放 body，并自动加 `Content-Type: application/json`。
- **响应取值**：JSON 用 `r.json()` 解析成 dict/list，`data["key"]` 取值（≈ Java `map.get()`），支持套娃 `data["headers"]["User-Agent"]`；纯文本用 `r.text`。**响应是什么格式就用什么方式取。**
- **断言**：`assert 实际 == 期望`，失败抛 AssertionError。`in` 做包含断言（UA 带版本号会变，`==` 不稳）。备注 `assert cond, f"..."` 让报错带上下文。
- **pytest**：收集（`test_` 开头函数全部找到）→ 执行 → 报告。一个函数 = 一个独立用例，挂一个不影响其他。
- **失败报告五件套**：谁挂 / 哪组数据（参数化名字带数据）/ 实际 vs 期望 / `where` 值来源 / `文件:行号`。
- **参数化**：`@pytest.mark.parametrize("url", [数据...])`，参数名必须等于函数形参；一份逻辑 × 多组数据 = 多个用例。
- **失败处置三分类**：测试错 → 改测试；系统错 → 报缺陷；说不清 → 问开发。
- **xfail**：`@pytest.mark.xfail(reason="...")` 已知问题留档，报告显示 `x` 而非红 `F`；修复后变 `xpass` 提醒摘标记。

## 五、真实项目案例：test_nikoapp.py

**靶子**：自己部署的 Java HTTP 服务（VMware CentOS 10 虚拟机，`192.168.247.129:8080`，systemd 开机自启）。这就是"运维部署的服务，测试来验证"——运维线 + 测试线在同一处合流。

**流程**（接口测试标准姿势）：

1. **先探测再写断言**——`curl -i` / `-w` 摸清接口真实行为，别拍脑袋定期望值
2. 写正向用例：根路径 200 + 正文含欢迎语
3. 写规范用例：不存在的路径应 404

**探测发现的问题**：

- 服务对**任何路径都返回 200**，没有 404 处理
- 响应头**没发 `Content-Type`**

判定为被测系统的问题（HTTP 规范：不存在资源该 404），用 `xfail` 留档跟踪：

```python
@pytest.mark.xfail(reason="服务未实现 404：任何路径都返回 200，已知缺口待修")
def test_unknown_path_returns_404():
    r = requests.get(BASE + "/foo")
    assert r.status_code == 404
```

用例保留、问题留档、报告不红。哪天服务修好，`xfail` 变 `xpass`，提醒摘标记。

**里程碑**：第一次凭自己的测试在真实系统上发现缺陷，并用规范方式跟踪。

## 六、下一步

- [ ] Allure 报告（豪华版可视化，简历硬料）
- [ ] 数据驱动外置：参数数据从 CSV/JSON 文件读（测开"数据驱动"完整形态）
- [ ] 测试接入 GitHub Actions（push 自动跑 pytest，与运维线 DevOps 简历条目合流）
- [ ] 抓包 Charles/Fiddler、Postman 对照、SQL 断言
