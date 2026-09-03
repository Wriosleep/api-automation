# API 接口自动化（requests + pytest）

从零到"在真实服务上写用例"，覆盖接口测试入门主干。

## 一、环境

| 项 | 值 |
|---|---|
| Python | 3.13.14（Microsoft Store 版，`C:\Users\66400\AppData\Local\Microsoft\WindowsApps\`） |
| requests | 2.32.3 |
| pytest | 9.1.1 |
| pytest-html | 4.2.0（可视化报告，已被 Allure 取代） |
| allure-pytest | 2.16.0（Allure 报告插件：跑测试时存 JSON 底稿） |
| pytest-rerunfailures | 16.6（重试：`--reruns 2 --only-rerun "5\d\d"`） |

> **坑**：本机装了三个 Python。能跑 pytest 的是 WindowsApps 那个（PATH 第一位，Code Runner 默认用它）。终端默认进 conda base（`D:\develop\miniconda3`），它**没装 pytest**。
>
> **解决**：终端先 `conda deactivate` 再跑 pytest，`python` 就回到 PATH 第一位的 WindowsApps 解释器。
>
> **排查三步**：`python --version` → `where python` → `python -m pytest`（报 No module 就是装错了解释器）。

## 二、运行

```bash
conda deactivate                      # 先退出 conda base
cd E:/2026/api-automation
# 跑测试（httpbin 抖动自动重试，只对 5xx 重试）
python -m pytest test_a5.py test_a6.py --reruns 2 --only-rerun "5\d\d"
# 要 Allure 报告：跑的时候加 --alluredir，再烤再开
python -m pytest test_a5.py test_a6.py --alluredir=allure-results --reruns 2 --only-rerun "5\d\d"
allure generate allure-results -o allure-report --clean   # 底稿烤成 HTML
allure open allure-report                                 # 起本地服务，浏览器打开
```

> pytest 文件**不能右键"运行"**（函数没被调用，只输出空结果），必须命令行跑。

## 三、文件与进度

### a 系列：练手脚本（requests 逐级递进，先跑脚本再转测试）

| 文件 | 干了什么 | 状态 |
|---|---|---|
| `lesson1_basic.py` | 演示版：完整骨架 + 注释，requests + assert | ✅ |
| `a1.py` | requests.get()` + `assert` 看状态码 | ✅ |
| `a2.py` | `for` 循环遍历 URL 挨个检查；assert 备注带上下文 | ✅ |
| `a3.py` | `r.json()` 解析响应体；dict 取值；`in` 包含断言 | ✅ |
| `a4.py` | POST + `json=` 发数据；回显校验 | ✅ |

### test 系列：pytest 测试文件（a 系列升级成正式用例）

| 文件 | 干了什么 | 状态 |
|---|---|---|
| `test_a5.py` | 用例层：4 个 httpbin 接口用例（GET/POST），只留断言，发请求走 `core/client` | ✅ 4 passed |
| `test_a6.py` | 用例层：参数化数据驱动，URL 从 `data/urls.json` 外置读入（Path 锚定） | ✅ 4 passed |
| `test_nikoapp.py` | 用例层：真实项目用例（VM 服务），切 `core/client` + xfail 留档 | ⚠️ 依赖 VM 在线 |

### 数据文件

| 文件 | 干了什么 |
|---|---|
| `data/urls.json` | test_a6 的参数数据（已是路径，base 由 config 拼接）。改这里 = 加/删用例，代码不动 |

### practice：本地练手 / 演示（不进仓库，`.gitignore` 已忽略）

| 文件 | 干了什么 |
|---|---|
| `practice/e502_script.py` | 脚本：GET `/status/502`，看原始 502 状态码 |
| `practice/demo_e502.py` | 演示"稳定失败"：断言 502=200，重试救不了（石头） |
| `practice/demo_flaky_sim.py` | 演示"瞬时抖动"：第一次坏第二次好，重试能接住（风） |

### 工程配置

| 文件 | 干了什么 |
|---|---|
| `.github/workflows/pytest.yml` | CI：push 到 main 自动跑 test_a5/a6，存 Allure 底稿并上传（含 5xx 重试） |
| `.gitignore` | 忽略生成物：`allure-results/` `allure-report/` `__pycache__/` `practice/` |
| `conftest.py` | 报告层 + 公共 fixture（`base_url`）：pytest 自动加载，所有测试共享 |
| `pytest.ini` | pytest 配置：注册 marker（smoke/slow）+ `--strict-markers` |
| `core/` | 底层封装层：`config.py`（环境/超时）+ `client.py`（`api_get`/`api_post`） |
| `report.html` `assets/` | 旧 pytest-html 报告产物（历史遗留，已提交，不再生成） |

> 生成物：`allure-results/`（Allure 底稿）、`allure-report/`（烤好的报告）每次跑完自动生成，已忽略不上传。

### 分层框架（执行者 vs 测试开发的分水岭）

把散在测试里的"发请求 + 判状态码"抽出来，分成四层，各管各的。**请求代码消失在了用例里**：

| 层 | 文件 | 管什么 | 想改哪只动这层 |
|---|---|---|---|
| 数据层 | `data/urls.json` | 测试输入数据 | 加/删用例 |
| 底层封装层 | `core/client.py` `core/config.py` | `api_get`/`api_post`、拼 BASE、统一超时 | 加鉴权/日志 |
| 用例层 | `test_*.py` | 只写业务断言 | 改断言/加用例 |
| 报告层 | `conftest.py` `pytest.ini` | 公共 fixture、marker、Allure 配置 | 配报告/标记 |

面试视角：测试开发看用例能一眼看懂"在测什么"，脚本执行者看到的是一堆 `requests`。

## 四、核心概念速查

- **请求 vs 响应**：请求 = 问服务器要东西，响应 = 服务器给的。**接口测试抓的是响应。**
- **GET vs POST**：GET 是取，POST 是送。`requests.post(url, json={...})` 把 dict 转 JSON 放 body，并自动加 `Content-Type: application/json`。
- **响应取值**：JSON 用 `r.json()` 解析成 dict/list，`data["key"]` 取值（≈ Java `map.get()`），支持套娃 `data["headers"]["User-Agent"]`；纯文本用 `r.text`。**响应是什么格式就用什么方式取。**
- **断言**：`assert 实际 == 期望`，失败抛 AssertionError。`in` 做包含断言（UA 带版本号会变，`==` 不稳）。备注 `assert cond, f"..."` 让报错带上下文。
- **pytest**：收集（`test_` 开头函数全部找到）→ 执行 → 报告。一个函数 = 一个独立用例，挂一个不影响其他。
- **失败报告五件套**：谁挂 / 哪组数据（参数化名字带数据）/ 实际 vs 期望 / `where` 值来源 / `文件:行号`。
- **参数化**：`@pytest.mark.parametrize("url", [数据...])`，参数名必须等于函数形参；一份逻辑 × 多组数据 = 多个用例。
- **失败处置四分类**：测试错 → 改测试；系统错 → 报缺陷；说不清 → 问开发；外部依赖不稳 → 重试或换靶子。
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

- [x] Allure 报告（本地 + CI）
- [x] 数据驱动外置（urls.json）
- [x] 测试接入 GitHub Actions（push 自动跑 pytest）
- [x] 搭分层框架（core 封装 / data 数据 / 用例层 / conftest+pytest.ini 报告层）
- [ ] Allure 加料：severity / steps / 截图
- [ ] GitHub Pages 托管报告（报告变网址）
- [ ] CSV 数据变体、抓包 Charles/Fiddler、Postman 对照、SQL 断言
