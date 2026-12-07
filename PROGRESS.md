# Python 学习进度交接单

> [!info] 用途
> 新开对话窗口时，先读这个文件，就能接上前面的进度，不用重新复述。
> 最后更新：2026-12-04（第 15 课 FastAPI 完成）

---

## 一、环境基线（必须先确认）

| 项 | 值 | 说明 |
| --- | --- | --- |
| 解释器 | `py` → **3.14.10** | `C:\Users\ssl\AppData\Local\Programs\Python\Python314\python.exe` |
| 禁用 | 裸 `python` = **3.13.14** | PATH 里有旧版本，一律不用 |
| 工程根 | `D:\frontend\Code\Python` | uv workspace，`requires-python = ">=3.14"` |
| 虚拟环境 | `.venv` | ruff / pytest / basedpyright 都在里面 |
| workspace 成员 | `14-packaging/textstat`、`15-fastapi/todoapi` | 见根 `pyproject.toml` |
| 编辑器 | CodeBuddy CN | 插件市场是 open-vsx，Pylance 装不上 |

> [!warning] 三个必踩的坑
> 1. **Windows 默认编码 cp936** —— 所有 `open()` / `read_text()` / `write_text()` 必须显式 `encoding="utf-8"`。3.14 在 Windows 上**仍然**是 GBK，不会因为版本新就自动好。
> 2. **agent 终端被注入 `PYTHONUTF8=1`** —— 它跑出来的编码 / 字节码结论不能直接当结论，涉及版本和编码要自己在本机终端验。
> 3. **IDE 保存自动格式化不生效** —— 根因是 `ms-python.python` 缺 `python-env-tools\pet.exe`，ruff server 卡在环境检测反复重启。**别再折腾 IDE**，统一走命令行。

### 标准检查命令

```bash
# 在 D:\frontend\Code\Python 下
.venv/Scripts/ruff.exe format .
.venv/Scripts/ruff.exe check .
uvx basedpyright --pythonpath .venv/Scripts/python.exe --project . src tests
.venv/Scripts/python.exe -m pytest
```

basedpyright 用 **standard** 档，`0 errors` 才算过。

> [!note] 多根工作区的坑
> `D:\frontend\.vscode\settings.json` 不属于任何 workspace folder → **无效**。
> 真正生效的是 `D:\frontend\Code\Python\.vscode\settings.json`。

---

## 二、已完成课程（01–15）

每课目录下统一有 `01_probe_*.py`（概念演示）和 `practice_*.py`（练习）。

| # | 目录 | 核心结论 | 踩过的坑 |
| --- | --- | --- | --- |
| 01 | `01-basics` | **变量是标签，注解是便签**；`/` 得 float、`//` 整除 | 类型红线（注解写了但解释器不管） |
| 02 | `02-sequences` | 切片**左闭右开**；`sort` 原地 / `sorted` 返回新；浅拷贝只拷一层 | — |
| 03 | `03-dicts-sets` | `KeyError` 优先用 `.get` / `setdefault`；集合运算 `& \| ^ -` | — |
| 04 | `04-control` | 三元条件式**顺序反直觉**（`a if cond else b`）；`for...else` 只在没 break 时执行 | FizzBuzz 写出死代码分支 |
| 05 | `05-functions` | **可变默认参数只求值一次**；`*args` 收元组、`**kwargs` 收字典；`nonlocal` 改外层 | — |
| 06 | `06-decorators` | 装饰器本质 `f = deco(f)`；`@wraps` 保元数据；三层 = 带参装饰器 | `reportReturnType` 警告；`ParamSpec` 与 PEP 695 `def timer[**P, R]` 两种写法 |
| 07 | `07-classes` | `self` 显式传；**没有真私有**（`_` 只是约定）；类属性全实例共享；`super()` 走 MRO | — |
| 08 | `08-modules` | `__name__` 两种身份（`"__main__"` / 模块名）；相对导入只在包内；`sys.path` 决定搜索路径 | 包结构一度导不进来 |
| 09 | `09-errors-io` | `try/except/else/finally` 四件套；`finally` 里的 return **会吞异常**；`raise ... from` 保因果链；`with` 靠 `__enter__/__exit__` | **cp936 编码**（本课最大坑） |
| 10 | `10-iterators` | 迭代协议 `__iter__/__next__`；生成器 **yield 后冻结现场**；生成器**一次性**；`itertools` 懒求值 | 生成器被重复消费 |
| 11 | `11-comprehensions` | 四种推导式；`if` 在 `for` 后是过滤、在前是三元；海象 `:=`；闭包**延迟绑定** | — |
| 12 | `12-oop-advanced` | `super()` 是「MRO 下一站」不是父类；容器协议 `__len__/__getitem__/__iter__`；`__slots__` 省内存；`Protocol` 是**结构化**鸭子类型 | `__getitem__` overload 的类型标注 |
| 13 | `13-pytest` | 断言**重写**（失败时展示表达式值）；`pytest.raises`；`parametrize`；fixture + `conftest.py`；**FAILED**（断言失败）vs **ERROR**（fixture / 收集失败） | — |
| 14 | `14-packaging` | uv workspace；**src 布局**；`[project.scripts]` 生成命令；三种启动方式等价 | `textstat example.txt -n 4` 跑不动；`--unique` 全局开关设计；RUF001-003 中文误报 |
| 15 | `15-fastapi` | pydantic 把「注解便签」变成**运行时门禁**；`Depends` 唯一目的是让测试能整体替换；装饰器路由是**运行时登记**；异常翻译只在边界层 | 依赖覆盖传**类**导致每请求新建空 store；`"yes"` 被宽松转成 `True`；57 条 `reportAny` |

> [!note] 14 / 15 是 package 型工程，不是单文件脚本
> 结构与启动方式见各自的 `pyproject.toml` 和 `src/*/__main__.py`。

### 第 15 课终检状态（2026-12-04）

```
python -m pytest                  → 12 passed in 1.23s
ruff format --check .             → 8 files already formatted
ruff check .                      → All checks passed!
basedpyright --project . src tests → 0 errors, 0 warnings, 0 notes
curl :8123/health                 → {"status":"ok"}
curl :8123/openapi.json           → 3 paths / 5 schemas
```

启动开发服务器：

```bash
cd D:\frontend\Code\Python\15-fastapi\todoapi
uv run uvicorn todoapi.app:app --reload --port 8123
```

---

## 三、跨课统一判据

> [!tip] 这些比单课结论更重要，新窗口不要重复讲
> 1. **可变对象共享陷阱是同一个坑**：`05` 可变默认参数、`07` 类属性共享、`02` 浅拷贝 —— 同源。
> 2. **红-绿-红**：改坏实现、确认测试变红，才算真测试。只看到绿等于没测。
> 3. **截图不是证据**：每个函数「成功一次 + 失败一次」都要亲眼看输出。
> 4. **期望值涉及计数 / 排序时，先用 `python -c` 算一遍**再写进断言。
> 5. **归一化逻辑抽成单一函数**（如 `textstat._words()`）能一次消灭一整类 bug。
> 6. **分层铁律**：`cli` 层只管 IO、逻辑进 `counter`；Web 里换成 `api` 层只管 HTTP、存储进 `store`。异常翻译只在边界层发生。

---

## 四、当前状态评估

- **已掌握**：基础语法、容器、函数、装饰器、OOP、模块、异常、生成器、推导式、pytest、打包 —— 全部有可运行代码为证。
- **相对薄弱**：类型标注高级用法（`ParamSpec`、overload）、`Protocol` 与结构化子类型的直觉、`__slots__` 这类性能向特性用得少。
- **学习习惯**：先问「用在什么场景」、追「为什么」、作业要 review、接受红-绿-红。

---

## 五、遗留事项

| 事项 | 状态 |
| --- | --- |
| `15-fastapi/todoapi/src/todoapi/api.py` 第 21–24 行注释 | **仍是修复前的错误写法**（`dependency_overrides[get_store] = TodoStore`），待确认后修正 |
| 第 15 课练习 | 已布置未做：① 加 `priority`（1–5，默认 3）② `GET /todos?done=` 过滤 ③ 标题重复返回 409（新增 `TodoTitleExistsError`） |
| `13-pytext_copy/` | 文件名含 `calc/test_calc/conftest`，但 4 个文件都与 `13-pytest/` **不同** —— 是当时做 textstat 测试的实验副本。用途待确认，**不要贸然删** |
| `__pycache__` × 9 处 | 本机跑 pytest 产生的字节码缓存，可随时删，不影响源码 |

### 第 15 课练习的验收判据

```bash
uv run pytest -q                                    # 全绿，总数 ≥ 19
uv run ruff check . && uv run ruff format --check .  # 全过
uvx basedpyright --pythonpath .venv/Scripts/python.exe --project . src tests
                                                    # 0 errors
```

外加人工判据：测试里必须有「实现写错就会红」的用例，且红-绿-红 的痕迹要能讲出来。

---

## 六、下一课候选

| 方向 | 说明 |
| --- | --- |
| **16 · 数据库（SQLAlchemy 2.x）** | 与 Express + Prisma 对照；把 `TodoStore` 换成真库，`api.py` 一行不动 —— 正好验证第 15 课的分层是否真的立住了 |
| 16 · pydantic 深挖 | `ConfigDict`、`field_validator`、嵌套模型、`model_dump` 各种模式 |
| 16 · async / await | 与 JS 的 Promise 对照，这块对前端转型最顺 |
| 16 · 类型系统补课 | `Protocol` / overload / `ParamSpec`，补 TS 薄弱点 |

推荐先走 **SQLAlchemy**：能直接检验第 15 课「换存储只改一个文件」这句承诺是不是真的。

---

## 七、新窗口开场白（可直接复制）

> 读 `D:\frontend\Code\Python\PROGRESS.md` 和 `D:\frontend\Code\Python\15-fastapi\todoapi` 的代码。
> 用 `py`（3.14.10），`python` 是 3.13.14 不许用；所有文件读写显式 `encoding="utf-8"`。
> 第 15 课 FastAPI 已通（12 passed / 0 errors），第 15 课练习待做。我要继续往下讲第 16 课。
