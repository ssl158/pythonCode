# Python 学习进度交接单

> [!info] 用途
> 新开对话窗口时，先读这个文件，就能接上前面的进度，不用重新复述。
> 最后更新：2026-12-14（21 课鉴权 + 分页、22 课测试重组、**23 课换 Postgres**）

---

## 一、环境基线（必须先确认）

| 项 | 值 | 说明 |
| --- | --- | --- |
| 解释器 | `py` → **3.14.10** | `C:\Users\ssl\AppData\Local\Programs\Python\Python314\python.exe` |
| 禁用 | 裸 `python` = **3.13.14** | PATH 里有旧版本，一律不用 |
| 工程根 | `D:\frontend\Code\Python` | uv workspace，`requires-python = ">=3.14"` |
| 虚拟环境 | `.venv` | ruff / pytest / basedpyright 都在里面 |
| workspace 成员 | `14-packaging/textstat`、`14-packaging/slugger`、`15-fastapi/todoapi` | 见根 `pyproject.toml`。⚠️ 成员**不会**被自动装进 `.venv`，`uv sync` 只按「当前项目」对齐 |
| 编辑器 | CodeBuddy CN | 插件市场是 open-vsx，Pylance 装不上 |
| 数据库 | SQLite（`15-fastapi/todoapi/todo.db`）**异步** | SQLAlchemy **2.1.10** + `aiosqlite`；`create_async_engine` / `async_sessionmaker`；测试用内存库 + `StaticPool`。⚠️ 2.1 起 `greenlet` 不再默认装，要 `sqlalchemy[asyncio]`。**表结构自 18 课起由 Alembic 管**，不再用 `create_all`。当前 `todos` **7 列 / 2 索引**（`ix_todos_title` UNIQUE、`ix_todos_owner` 普通）/ 3 行实验数据 |
| 迁移工具 | **Alembic 1.20.1** | `15-fastapi/todoapi/migrations/`（`-t async` 模板）；**五条迁移**：`8bba7496f5de` init → `021ca5c8fc58` add due_date → `6cf49a05eb14` add owner → `33e29eb786cc` add owner index → `980328bcc0fc` use timestamptz（head）。⚠️ 它用 `encoding="locale"` 读 `alembic.ini`，中文 Windows 下就是 **GBK** |
| 数据库 | **SQLite（默认，`todo.db`）** + **Postgres 18.7（WSL，`todo_dev` / `todo_test`）** | 同一个 `DATABASE_URL` 环境变量切换；SQLite 上 `DateTime(timezone=True)` 是空转，PG 上才是真 `timestamptz` |
| 认证 | **FastAPI 内置 `HTTPBearer`** | `src/todoapi/auth.py`；`auto_error=False` 自己抛 401（带 `WWW-Authenticate: Bearer`）；token 表写死在 `TOKENS`，生产环境换 JWT / session，接口不变 |
| 测试结构 | `15-fastapi/todoapi/tests/` **9 个文件 / 61 条** | `conftest.py`（唯一建库逻辑 + `client` / `raw_client` / `two_todos`）+ 8 个按职责分的测试文件：`health` 1 / `crud` 13 / `validation` 16 / `uniqueness` 4 / `list_query` 11 / `datetime` 8 / `auth` 6 / `store` 2。⚠️ `pyproject.toml` 有 `addopts = "-q --tb=short"`，命令行再加 `-q` 会变 `-qq`（只输出文件计数），看逐条 ID 要用 `-o addopts=""` |
| HTTP 测试客户端 | **`httpx2`**（不是 httpx） | 包名和 import 名都是 `httpx2`；`from httpx2 import ASGITransport, AsyncClient` |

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

测试要跑**两遍**（23 课起）：

```powershell
cd 15-fastapi/todoapi
uv run pytest                       # ① SQLite 内存库（默认）

$env:TEST_DATABASE_URL = "postgresql+asyncpg://todo_user:todo_pass_2026@127.0.0.1:5432/todo_test"
uv run pytest                       # ② Postgres
Remove-Item Env:TEST_DATABASE_URL   # 跑完清掉，避免影响后面的会话
```

> [!warning] `TEST_DATABASE_URL` 里必须含 `test` 字样
> `conftest.py` 会 `drop_all`，安全闸是「非 SQLite 且不含 test → `pytest.exit`」。**别把它指向 `todo_dev`。**

> [!note] 多根工作区的坑
> `D:\frontend\.vscode\settings.json` 不属于任何 workspace folder → **无效**。
> 真正生效的是 `D:\frontend\Code\Python\.vscode\settings.json`。

---

## 二、已完成课程（01–23）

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
| 14 | `14-packaging` | uv workspace；**src 布局**；`[project.scripts]` 生成命令；三种启动方式等价。**12-08 重做**：新建 `slugger` 包，走完整链路 `uv init --package` → `uv sync` → `uv build` → 干净 venv 装 whl 验证 | `textstat example.txt -n 4` 跑不动；`--unique` 全局开关设计；RUF001-003 中文误报；**workspace 成员 ≠ 自动安装**（`uv sync` 按「当前项目」对齐，根目录跑会把成员卸掉，`slugger.exe` 也随之消失）；**`uv build` 输出跟 cwd 走、不跟包走**；根项目缺 `[build-system]` 时 setuptools 回退，把 `demo/` 12 个练习脚本打进 whl |
| 15 | `15-fastapi` | pydantic 把「注解便签」变成**运行时门禁**；`Depends` 唯一目的是让测试能整体替换；装饰器路由是**运行时登记**；异常翻译只在边界层 | 依赖覆盖传**类**导致每请求新建空 store；`"yes"` 被宽松转成 `True`；57 条 `reportAny`；**`model_copy` 不校验**（pydantic 后门，能把必填字段改成 `None` 并一路吐给客户端）；**端点内抛的 `ValidationError` 被 FastAPI 0.165 吞成假 404**（`{"detail":"Not Found"}`，不冒泡、不进 handler、`except` 抓不到）；`DecoratedCallable = TypeVar(bound=Callable[..., Any])` 使 `@app.exception_handler` 的签名**零类型约束**（`from urllib.request import Request` 都能 0 errors） |
| 16 | `15-fastapi/todoapi`（**原地改造，未新建目录**） | **Engine / Session / Base 三层**：Engine 进程级、Session 一个请求一个、Base 持 metadata；`Session` 是**工作单元**（add 攒着，commit 一起落）；`UNIQUE` 约束取代应用层「先查再插」；`Todo.model_validate(row, from_attributes=True)` 让 ORM 对象变成 pydantic 模型且**不用改 models.py** | `list_all` 条件写反（命令式 `if x is None` → 声明式必须 `if x is not None`）；**`created_at` 漏传 → NOT NULL 违反 → 被 `except IntegrityError` 伪装成 409「标题已存在」**；`session.get()` 返回 `TodoRow | None` 但 `update` 没检查 → `AttributeError` 而非 404；**SQLite 内存库每个连接一个库**，必须 `StaticPool` 否则 `no such table`；fixture 连真实 `todo.db` 导致 **16 条红**（一个根因五种脸：脏数据 / id 不归 1 / 撞 UNIQUE / `KeyError: 'id'` / 硬编码 id 失效） |
| 17 | `15-fastapi/todoapi`（**原地改造，全面异步化**） | **`async def` 返回的是 coroutine，不 `await` 就一行都不执行**（惰性；JS 的 Promise 是构造即启动，相反）；`await` 的语义是「在这里等」→ 串行，并发必须 `gather` / `TaskGroup`；`create_async_engine` + URL 带 `+aiosqlite`；`create_all` 同步 API 要用 `await conn.run_sync(...)` 桥接（greenlet 的用武之地）；除 `session.add()` 外所有 session 操作都要 `await` | 示例 `asyncio.run(asyncio.gather(...))` **本身就是错的**（参数先求值，循环还不存在 → `RuntimeError: no current event loop`）；惰性在真实项目的症状是 **`ResponseValidationError` + `RuntimeWarning: coroutine ... was never awaited`**，症状离原因极远；`with`/`async with` 报错是**双向**的且会说 `Did you mean...`；fixture 塞同步 `sessionmaker` → 12 个 basedpyright 错；**注解没跟着改 → 32 条测试全绿但 basedpyright 12 errors**（运行时读不到注解，工具读得到）；`AsyncClient` 必须显式给 `base_url`（`TestClient` 自带）；测试客户端是 **`httpx2`** 不是 `httpx` |
| 18 | `15-fastapi/todoapi`（**原地改造，把表结构交给 Alembic**） | **Alembic 是命令式的**：`--autogenerate` 只做「库 vs 模型」的**结构 diff**，它是辅助不是答案；**`stamp`（只写版本号，不执行 DDL）vs `upgrade`（真执行）**；baseline 迁移**必须真能建表**（对着有表的库跑 autogenerate 只会得到空迁移 → 同事 clone 后 `upgrade head` 拿到空库）；**加 NOT NULL 列到有数据的表要三步**：加可空列 → `op.execute(UPDATE ...)` 填值 → `batch_alter_table` 改约束；`batch` 靠**重建表**实现（实测**索引与数据都保留**：反射 → 建临时表 → 复制 → 删旧 → 改名 → 重建索引）；迁移里可以有 **DML**，这是它区别于「改 model 重建库」的根本 | `alembic.ini` 里一句中文注释 → **`UnicodeDecodeError: 'gbk' codec can't decode byte 0xab`**（Alembic 用 `encoding="locale"` 读 ini；**`PYTHONUTF8=1` 实测无效** —— UTF-8 mode 只改 stdio/filesystem，`locale.getencoding()` 仍返回 `cp936`；`chcp 65001` 同理无效）；ruff 的 `exclude` 写进 `[tool.ruff.lint]` **静默失效**（不报 unknown key，就是不生效），且必须用 **`extend-exclude`**（`exclude` 会「覆盖」默认排除列表，把 `.venv` 一起扫进来）；`create_all` 建的库**没有 `alembic_version` 表**；`Mapped[str]` 无 default 时 autogenerate 给出 `nullable=False` 单条 → SQLite 表非空时**直接拒绝**（`Cannot add a NOT NULL column with default value NULL`）；ORM 的 `default=` **不进 DDL**，裸 SQL 插入照样被 NOT NULL 拦；加了 NOT NULL 列后 `store.create` 不传该列 → **16 条红**（**迁移只管旧数据，新数据靠应用层**） |
| 19 | `15-fastapi/todoapi`（**原地改造，把 `owner` / `due_date` 接进 API**） | **`null` 的作用由目标列的 `nullable` 决定**：`priority: null` → 忽略、`due_date: null` → 清空。查 `TodoRow.__table__.columns[k].nullable`，**不写第二份真相**；`model_dump(exclude_unset=True)` 已区分「没传」（不在 dict）和「传 null」（在 dict 且为 None）—— 信息是在 `if v is not None` 那步丢的；`api.py` **第 4 次 0 改动**（契约形状没变，变的只是「每种形状允许什么值」，归 `models.py` 管） | `TodoUpdate.owner` 直接复制 `TodoCreate` 的 `str` + `default="unknown"` → `PATCH {"owner": null}` 在 **pydantic 入口就 422**（`string_type`），请求到不了 store。**复制的是字段名，带上的却是语义，而语义恰好在两个模型里相反**。另：断言若只写 `status_code == 200`，`if v is not None` 这个 bug **根本不会红**（照样 200，只是没改）—— 必须断言 `body["due_date"] is None` |
| 20 | `15-fastapi/todoapi`（**原地改造，把 pydantic 的默认行为调紧**） | `extra="forbid"` 把「多余字段静默丢弃」变 422，且 `loc` **直指拼错的字段名**（`('priorit',)`）；`str_strip_whitespace=True` 在**约束之前**执行 —— `'   '` 先剥成 `''`，再被 `min_length=1` 拦，**两条配置合起来**才挡住全空格标题；`model_validator(mode="after")` 必须 `return self`（忘 return 整个模型变 None）；`AwareDatetime` / `FutureDatetime` 可用 **`Annotated` 叠加**，两个约束同时生效；**语义约束加在入口、不加在出口**（`Todo.due_date` 保持宽松 `datetime`）；3.14 **PEP 649** 延迟求值注解 → 类体内可直接写自身类名 `-> TodoUpdate`（3.13 同一段代码 `NameError`） | **43 条全绿时那三条新约束毫无保护**（假绿第 4 形态：新加的保护没测试覆盖）；删 `extra="forbid"` 后 `{"xxx":1}` 被「空 PATCH」校验兜住 → **状态码仍是 422**，只有 `loc` 从 `['body','xxx']` 变成 `['body']` —— **只断言状态码就永远发现不了**（多重防御互相掩盖）；`create_model` 生成的模型类型是 `type[BaseModel]`，**字段全对类型检查器不可见**（basedpyright: `Cannot access attribute "title" for class "BaseModel"`，2 errors）→ 为 DRY 牺牲全部类型检查，**19 课那次复制反而是对的** |
| 21 | `15-fastapi/todoapi`（**原地改造，第一次加功能**：鉴权 + 分页） | **身份只能来自凭证，不能来自请求体** → 删 `TodoCreate.owner` / `TodoUpdate.owner`，客户端再传就靠 20 课的 `extra="forbid"` 拦成 422；**别人的资源返回 404 而不是 403**（403 等于告诉攻击者「id=57 确实存在」，他能枚举出全库 id）；`HTTPBearer(auto_error=False)` 自己抛 401 的理由不是「默认给 403」（**那是老版本行为，0.165 实测默认也是 401**），而是**只有自己抛，才能断言「这条 401 是我的代码产生的」**；`Depends(get_current_user)` + `CurrentUser = Annotated[str, Depends(...)]`；分页 `Query(ge=1, le=100)` 放进 `Annotated`（新版推荐写法，`ge/le` 直接进 OpenAPI）；**`ORDER BY` 是分页的一部分，不是美化** | **入口加一道认证，下游所有错误都被它挡住** —— 47 条红里只有 1 条是真 bug（`store.create` 漏传 `owner`），其余 46 条全是 401 的连锁；18 课给 `owner` 加的 `default="unknown"` **成了这个 bug 的遮羞布**（漏传→静默写 `unknown`→12 条位置各异的 404，而不是一条 `IntegrityError`）；`store.delete` 写成 `TodoRow(todo_id=..., owner=...)` 再 `session.delete` —— SQLAlchemy **不支持「只给主键直接删」**（要 persistent 对象），且**绕过了 owner 校验**；**缺 `ORDER BY` 时 60 条测试全绿**，因为 SQLite 的 `INTEGER PRIMARY KEY` 就是 rowid、全表扫描天然按它返回；**白盒断言在测试里重抄一遍语句 = 假红**（删 `store.py` 的 `order_by` 不会红），必须抽 `_list_stmt()` 让测试直接调；`PATCH {"owner": ...}` 从「null 被忽略」变成「`extra_forbidden`」（契约变了，测试跟着变是对的） |
| 22 | `15-fastapi/todoapi`（**只动测试**：633 行单文件拆成 9 个文件） | **纯重构的定义是「生产代码 0 行、断言 0 处」**，这次两条都成立；`conftest.py` 的 fixture 由 pytest 自动发现（沿目录向上找，作用域=该目录及子目录），**测试文件里 import 它反而是错的**；拆分判据是**「改哪块生产代码会让这个文件红」**，不是「行数平衡」；`_make_client(with_auth=...)` 把「要不要 override 认证」参数化，替代了原来的两份重复实现 | **重构的客观判据不是「全绿」，是「测试集合快照对比」** —— 全绿只证明「跑起来的都对」，证明不了「该跑的都在」，搬丢 5 条照样全绿；对比时必须**先去文件名前缀再 sort**（两边排序时机不同，否则排序差异会伪装成内容差异，我第一遍就误判了）；`Select[tuple[TodoRow]]` 是**错的**，SQLAlchemy 2.1 里 `select(TodoRow)` 推断为 `Select[TodoRow]` —— 这个错从 21 课抽 `_list_stmt` 时就存在，**跨了一课 + 61 条测试 + 一次全量验收都没抓到**，因为类型标注运行时不参与逻辑（判据 14 第四次兑现）；`authed_client` 是从未被使用的死代码；`tests/__pycache__/test_api.*.pyc` 残留会让 `grep` 搜到已删文件的符号 |
| 23 | `15-fastapi/todoapi`（**换环境，不是改代码**：SQLite → Postgres 18） | **换库检验的不是代码，是「测试的覆盖边界」**。PG 实测三件事：① 5 条迁移在 PG 上 `downgrade -1` → `upgrade head` **双向可逆**（`postgresql_using="created_at AT TIME ZONE 'UTC'"` 明确指定 naive 值按 UTC 解释，不靠 session 时区）；② `DateTime(timezone=True)` 在 **SQLite 上是假的** —— `batch_alter_table` 重建后的 DDL 仍是 `created_at DATETIME`，存的是无时区字符串，方言直接忽略 `timezone=True`；PG 上才是真 `timestamptz`；③ **两个驱动的「唯一冲突」错误对象零重叠**：PG 给 `sqlstate='23505'`（`pgcode` 同值），SQLite 给 `sqlite_errorname='SQLITE_CONSTRAINT_UNIQUE'` + `sqlite_errorcode=2067`，而 **`constraint_name` 两边都没有**（SQLAlchemy 的 `AsyncAdapt_asyncpg_dbapi` 把 asyncpg 原生有的那个属性吃掉了）；定位信息只剩 `str(orig)` —— PG 是索引名 `ix_todos_title`、SQLite 是 `todos.title`。修法：**按方言分支，进了哪个分支就只看那个方言的定位串** | **`permission denied for schema public` 让 61 条全变 `ERROR`（不是 `FAILED`）** —— `ERROR` = fixture 挂了、测试根本没跑；PG 15 起 `public` schema 归 `pg_database_owner`，默认只给 `PUBLIC` USAGE 不给 CREATE。**`todo_dev` 能建表是因为有人在那儿 `GRANT` 过一次，`todo_test` 建不了才是默认状态** —— 又一个「环境里躺着的偶然」；`pytest.exit(...)` 默认退出码是 **2**（实测，不是 0 也不是 4），且 `uv run pytest \| tail` 的 `$?` 拿到的是 `tail` 的 0，要 `> /tmp/x.log` 再读 `$?`；basedpyright 的 `--pythonpath .venv/...` 在 `todoapi/` 下**指不到** —— venv 在仓库根 `D:\frontend\Code\Python\.venv`，指错会凭空冒出 28 个 `Import "pytest" could not be resolved`；`_is_unique_violation` 被内联后成了**死函数**，basedpyright 不报（`reportUnusedFunction` 默认关）、ruff 只从 `SIM103` 侧面提示，**两个工具都没说「这个函数没人用」** |

> [!note] 14 / 15 / 16 / 17 / 18 / 19 / 20 / 21 / 22 / 23 都是 package 型工程（同一个 `15-fastapi/todoapi`），不是单文件脚本
> 结构与启动方式见各自的 `pyproject.toml` 和 `src/*/__main__.py`。

### todoapi 终检状态（2026-12-14，23 课换 Postgres 之后）

```bash
cd D:\frontend\Code\Python\15-fastapi\todoapi

# ① SQLite（默认路径，不设 TEST_DATABASE_URL）
uv run pytest                     → 61 passed（9 个测试文件，3.1s）

# ② Postgres（同一个 conftest，换 TEST_DATABASE_URL 即可）
$env:TEST_DATABASE_URL = "postgresql+asyncpg://todo_user:***@127.0.0.1:5432/todo_test"
uv run pytest                     → 61 passed（10.8s，3.4×）

uv run ruff check .               → All checks passed!
uv run ruff format --check .      → 19 files already formatted
uvx basedpyright --pythonpath D:\frontend\Code\Python\.venv\Scripts\python.exe --project . src tests
                                  → 0 errors, 0 warnings, 0 notes
uv run alembic check              → No new upgrade operations detected.（对 PG todo_dev）
uv run alembic current            → 980328bcc0fc (head)，共 5 条迁移
```

测试文件分布（22 课拆分后）：

```
tests/  conftest.py  health 1 · crud 13 · validation 16 · uniqueness 4
        list_query 11 · datetime 8 · auth 6 · store 2          = 61
```

> [!note] 八次改造的账本（16 换存储 / 17 异步 / 18 加迁移 / 19 接字段 / 20 收紧校验 / 21 加功能 / 22 测试重组 / **23 换库**）
> | 层 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | **23** |
> |---|---|---|---|---|---|---|---|---|
> | `api.py` | **0 行** | 8 个 `def` → `async def` | **0 行** | **0 行** | **0 行** | **第二次大改**：5 路由加 `CurrentUser` + 2 个 `Query` 参数 | **0 行** | **0 行** |
> | `auth.py` | — | — | — | — | — | **新增** | **0 行** | **0 行** |
> | `models.py` | **0 行** | **0 行** | **0 行** | 三模型各 +2 字段 | **主要改动**（`model_config` + validator + 类型别名） | 删 `owner` ×2 | **0 行** | **0 行** |
> | `store.py` | 全重写 | 全重写（加 `await`） | **0 行** | +5 行 | **0 行** | 5 方法加 `owner` + 抽 `_list_stmt` | 1 行（修 `Select[...]` 标注） | **判据重写**：`_is_title_conflict` 按方言分支（`sqlstate` / `sqlite_errorname`），删掉被内联后的死函数 |
> | `orm.py` | 新增 | **不动** | 加 2 列 | **0 行** | **0 行** | `owner` 加 `index=True` | **0 行** | `created_at` / `due_date` 加 `DateTime(timezone=True)` |
> | `db.py` | 新增 | 改 3 行 | **0 行** | **0 行** | **0 行** | **0 行** | **0 行** | `DATABASE_URL` 改为可被环境变量覆盖，`_connect_args` 按方言分支 |
> | `migrations/` | — | — | **新增**（3 个迁移） | **0** | **0** | **第 4 条**（`add owner index`） | **0** | **第 5 条**（`use timestamptz`，`batch_alter_table` + `postgresql_using`，跨 SQLite/PG 双通） |
> | `tests/` | 只改 fixture | fixture + 31 条全加 `await` | **0 改动** | +6 条 | **+9 条**；另有 2 条老测试改 payload（契约变严） | +6 条真认证（`raw_client`）+ 2 条改判 + 6 条分页 + 1 条白盒 | **全文件拆分**：633 行 1 文件 → 9 文件，**61 条不变** | 只改 `conftest.py`：读 `TEST_DATABASE_URL` + 安全闸 + `drop_all/create_all`；**61 条 0 改动** |
> | **老断言** | **0 改动** | **0 改动** | **0 改动** | **0 改动** | 结构 0 改动，2 处 payload 加时区 | 2 条改判（`TodoUpdate.owner` 被删），其余 0 | **0 改动** | **0 改动** |
>
> 八次改造，**断言八次都没被放松** —— 这是「测试写的是行为」的唯一客观证据。21 课那 2 条改判是因为契约变了，不是为了让测试变绿。
> 另一条规律：**`models.py` 只有「契约变」才动** —— 19 课变**形状**（加字段）、20 课变**约束**（`forbid` / 时区 / 非空 PATCH）、21 课**删字段**（身份改由凭证决定）。16/17/18/22/23 改的都是「怎么存取 / 怎么组织 / 在哪个库上跑」，契约没动。
> **21 课是第一次「加功能」**（前五课全在改基础设施），它同时穿透 6 层 —— 这才是分层的正常形态：**加功能本来就该穿透多层，分层保证的是「每一层的改动都是它该管的」**，而不是「改的文件少」。
> **22 课是第一次「只动测试」** —— 生产代码 0 行、断言 0 处，是三次形态里唯一能完全验证「纯重构」的机会：判据不是全绿，是**测试集合零差异**。
> **23 课是第一次「换环境」** —— 生产代码只动了 3 处（`orm.py` 的时区语义、`db.py` 的 URL 来源、`store.py` 的错误判据），全部是**与方言强耦合**的地方。其余 60 行生产代码一个字没改，但它们在 PG 上的行为是**第一次被验证**。
> 反过来，断言依赖框架 API 时就会跟着变 —— 换 FastAPI 为 Flask，`client.get` 的返回对象变了，断言就得改。这就是它的边界。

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
> 7. **假绿的第一、二种形态**：① 只断言状态码（`== 422` 却不知道为何 422）；② 只断言数量（过滤条件写反，`len` 照样对）。判据不是「看着绿」，是**能说出「实现写错时这条断言会怎么红」**。（第三种见 13）
> 8. **`Any` 是类型检查的关闭键**：`slugify(**vars(args))` 的 `dict[str, Any]`、FastAPI 的 `Callable[..., Any]` —— 同源。标注一旦退化成 `Any`，basedpyright 立刻闭嘴，运行时错误全部放行。
> 9. **同一个异常类型只在一处被处理**：路由内的 `try/except` 会屏蔽 `app.exception_handler`，两者共存不是双保险而是「后者失效」。要分层处理就必须用**不同的异常类型**。
> 10. **换范式时条件方向会翻**：命令式 `if x is None: 特殊处理` → 声明式 `if x is not None: 加条件`。机械照搬必错；换写法后第一件事是**重算每个分支**，不是复制。
> 11. **异常翻译要按「具体约束」不能按「异常大类」**：`IntegrityError` 涵盖 UNIQUE / NOT NULL / FK / CHECK，一把梭会把内部 bug 伪装成业务 409（16 课实测：漏传 `created_at` 报成「标题已存在」）。
> 12. **测试只改 fixture、不改断言 = 测试写对了**：实现换了靶子要变，行为换了断言才变。断言跟着实现改，说明耦合太深。
> 13. **假绿的第三种形态：测试路径 ≠ 生产路径**。`dependency_overrides` 把真实工厂整个换掉 → 32 条全绿，但 `TodoStore()` 用默认工厂当场 `TypeError`。**被替换掉的那部分永远没人测**，要给默认路径留一条冒烟测试。
> 14. **注解写错，运行时不管，工具管**：32 条测试全绿的同时 basedpyright 报 12 errors（`sessionmaker[Session]` 却传 `async_sessionmaker[AsyncSession]`）。**测试证明行为对，类型检查证明描述对，少任何一个都漏一类问题**。
> 15. **`async def` 的调用是惰性的**：不 `await` 就一行都不执行。症状离原因极远 —— 表现是 `ResponseValidationError` + `RuntimeWarning: coroutine ... was never awaited`，不是异常，程序照常退出。JS 的 `Promise` 是构造即启动，**这是两种语言最容易混淆的地方**。
> 16. **`--autogenerate` 是「结构 diff 工具」，不是「迁移生成器」**：它只比「库 vs 模型」，**完全不知道表里有几行数据**。凡是涉及数据的改动（加 NOT NULL 列、拆字段、洗数据）必须手写。Prisma 遇到这种情况会强制你给默认值，Alembic 更自由也更危险。
> 17. **迁移只管旧数据，不管新数据**：Alembic 解决「库里已有的行怎么办」，**完全不解决「以后新数据怎么进来」**。约束一变严，应用层必然要跟上 —— 18 课实测：加 NOT NULL 列后 `store.create` 不传该列，16 条测试当场红。
> 18. **配置文件写 ASCII，不写本地语言**：`alembic.ini` 被 `configparser` 以 **`encoding="locale"`** 读取（中文 Windows = GBK），一句中文注释就 `UnicodeDecodeError: byte 0xab`。**`PYTHONUTF8=1` 实测无效** —— UTF-8 mode 只改 stdio/filesystem，`locale.getencoding()` 仍返回 `cp936`；`chcp 65001` 改的是 OEM 码页，也不是它。对照：`pyproject.toml` 安全（TOML 规范强制 UTF-8）。
> 19. **配置写错段会被静默忽略**：ruff 的 `exclude` 属于 `[tool.ruff]`，写进 `[tool.ruff.lint]` 不报 unknown key、也不生效。且必须用 **`extend-exclude`** —— `exclude` 是**替换**默认排除列表（`.venv` / `__pycache__` / `dist` 全丢），`extend-exclude` 才是追加。**不报错 ≠ 起作用**，跟判据 7 的假绿同源；验证手段是 `ruff check --show-files`，直接看它扫了哪些文件。
> 20. **`downgrade()` 必须当天跑一次**：写下就忘的回滚路径等于不存在。成本 10 秒（`downgrade -1` + `upgrade head`），收益是「回滚确定可用」。同理，`alembic check` 是唯一能证明「模型和库一致」的手段，别靠肉眼。
> 21. **`null` 的作用由目标列的 `nullable` 决定，不写第二份真相**：同一句 `if v is not None`，对 `priority`（NOT NULL）是对的，对 `due_date`（可空）就是 bug —— 它让「清空截止日期」这个操作永远做不到。解法是查 `TodoRow.__table__.columns[k].nullable` 分流，而**不是**在 store 里硬编码「哪些字段不能为 null」。加新字段不用改 store，约束的真相只有 `orm.py` 一处。这是判据 6 的延伸：校验/规则的位置，由「谁是真相源」决定。
> 22. **pydantic 的 PATCH 模型只能靠复制，而复制会带上语义**：Python 没有 `undefined`，「不传」只能用 `X | None` + `default=None` 表达，所以 `TodoUpdate` 没法继承 `TodoCreate`（父类的必填/默认值会一起继承）。**复制字段名是标准做法，但复制时会把 `str` 和 `default="unknown"` 一起带过来 —— 而这两个在 PATCH 模型里语义相反**（19 课实测：`PATCH {"owner": null}` 在 pydantic 入口就 422，请求到不了 store）。⚠️ **20 课推翻了本条原来的建议**：`pydantic.create_model` 生成的模型类型是 `type[BaseModel]`，字段对 basedpyright **完全不可见** —— 在「复制十几个字段」和「丢掉全部类型检查」之间，**选复制**（见判据 25）。
> 23. **假绿的第四种形态：新加的保护没有测试覆盖**。20 课加了三条约束（`extra` / `strip` / 空 PATCH），**43 条测试依然全绿** —— 因为现有 payload 全是合法的，从来不触发那三个分支。判据不是「测试绿不绿」，是**「把这条配置删掉，会不会有测试红」**。更隐蔽的一层：**多重防御会互相掩盖** —— 删 `extra="forbid"` 后 `{"xxx":1}` 被「空 PATCH」校验兜住，状态码仍是 422，只有 `loc` 从 `['body','xxx']` 变 `['body']`。所以「三对三」逐条删的验证不能省。
> 24. **语义约束加在入口，不加在出口**。`AwareDatetime` / `FutureDatetime` 只给 `TodoCreate` 用；`Todo`（响应模型）必须保持宽松的 `datetime` —— 否则库里存量的 naive 值一读就 500，`FutureDatetime` 更狠，**所有已过期的任务都读不出来**。响应模型的职责是「如实反映库里有什么」，不是「替数据库判断合法性」。
> 25. **`create_model` 是 `Any` 形态的第三个变体**：① `**vars(args)` → `dict[str, Any]`（14 课）；② `@app.exception_handler` → `Callable[..., Any]`（15 课）；③ **`create_model` → `type[BaseModel]`，字段全部不可见**（20 课实测：`Cannot access attribute "title" for class "BaseModel"`）。三者同源 —— **框架提供的「简化写法」，代价往往是静态类型信息消失**。判据：凡是让类型退化成 `Any` / `Unknown` / `BaseModel` 的写法，都要问「省下的那点重复，值不值一条编译器保护」。
> 26. **入口的守卫会遮蔽下游所有错误**：21 课在路由挂上 `Depends(get_current_user)` 后，47 条测试红了 —— 但只有 **1 条**是真 bug（`create` 漏传 `owner`），其余 46 条全是 401 的连锁。**调试策略：一次只解开一层。** 先把认证 override 掉让路通，剩下的才是真问题；反过来先改 `store` 再改测试，最后才发现全都 401，会绕一大圈。
> 27. **别人的资源返回 404，不返回 403**：403 的语义是「存在但不是你的」，等于告诉攻击者「id=57 确实存在」—— 他可以枚举出你库里所有 id 和总量。404 让「不存在」和「不是你的」在响应上**完全一致**。宁可让合法用户看到 404，也不泄露存在性。
> 28. **默认值是双刃剑**：18 课给 `owner` 加 `default="unknown"` 是为了让 16 条红变绿（加 NOT NULL 列时 `create` 没传）；21 课它就成了 bug 的遮羞布 —— 漏传 `owner` 不报错，静默写入 `unknown`，最后用 **12 条位置各异的 404** 来通知你。对照 16 课的 `created_at`（无 default）：一个 `IntegrityError` 直指 `store.py:49`，1 分钟定位。**能炸的默认值比静默兜底的默认值好。**
> 29. **假绿的第六形态：开发环境的物理实现掩盖了跨环境语义差异**。SQLite 的 `INTEGER PRIMARY KEY` 就是 rowid，全表扫描天然按它返回 —— 所以**缺 `ORDER BY` 时分页测试 60 条全绿**。这不是测试写错了，是**测试环境本身的认识论局限**：你在 SQLite 上无论怎么测都测不出「顺序不确定」。判据：你测的是「这台机器上的行为」还是「契约保证的行为」？换 Postgres 立刻现原形。
> 30. **假红：白盒断言不能手抄被测代码**。21 课为了守住 `ORDER BY` 写了 `assert "ORDER BY" in str(stmt).upper()`，但 `stmt` 是在**测试里重写**的 —— 于是「删 `store.py` 的 `order_by`」不会红，只有「删测试里那句」才红。**结果对了，因果关系错了。** 修法是把语句拼装抽成 `_list_stmt()`，测试直接调它。判据同判据 7：**说得出「实现坏了它怎么红」吗？**
> 31. **重构的客观判据是「测试集合零差异」，不是「全绿」**：全绿只证明「跑起来的都对」，证明不了「该跑的都在」—— 搬丢 5 条测试，剩余 56 条依然全绿。手段是 `pytest --collect-only` 的前后快照 diff。⚠️ 对比时必须**先去文件名前缀再 sort**：两边排序时机不同时，排序差异会伪装成内容差异（22 课第一遍 diff 出一大片，全是假象）。
> 32. **拆分测试文件的判据是「改哪块生产代码会让它红」**，不是「行数看起来差不多」。22 课第一版按行数平衡，把 23 个函数塞进 `test_validation.py`（231 行）、`test_crud.py` 只剩 7 条；按职责重分后是 13 / 16 / 4 / 11 的自然分布。**一个测试文件对应一块生产代码，对不上就是放错了。**
> 33. **纯重构 = 生产代码 0 行 + 断言 0 处**，两条都成立才算。22 课是八次改造里唯一满足的（其余七次每次都动了生产代码）。这类重构最容易被「顺手优化」破坏 —— 一旦改动混进来，「这处改动是否影响了行为」就再也说不清了。**做纯重构时，看到问题只记下来，不动手。**
> 34. **匹配错误用错误码，不用错误消息；且必须按方言分支**。`str(orig)` 是**给人看的** —— 驱动换个措辞就断，而且断了不报错，只会静默把 409 变成 500。PG 用 `sqlstate == "23505"`（SQL 标准码），SQLite 用 `sqlite_errorname == "SQLITE_CONSTRAINT_UNIQUE"`；两者**零重叠**（实测 `constraint_name` 两边都没有，`sqlstate` 只有 PG 有，`sqlite_errorname` 只有 SQLite 有）。定位到具体列时，PG 的消息里是索引名（`ix_todos_title`）、SQLite 是表.列（`todos.title`）。⚠️ 千万别写成「PG 的串 OR SQLite 的串」—— 那会让一个方言的字符串在另一个库里**碰巧命中**，静默通过，而这一整类 bug 的主题恰好就是「静默通过」。
> 35. **假绿的第七形态：测试库的 schema 不是生产库的 schema**。`conftest.py` 用 `Base.metadata.create_all` 从 ORM 直出建测试库，生产库是**迁移链**建的 —— 两条路没有任何测试保证一致（`todo_test` 里查不到 `alembic_version` 表就是证据）。加上 URL 曾硬编码 `sqlite+aiosqlite://`，**61 绿从未在 PG 上跑过哪怕一次**。判据：「测试跑在哪个库上」必须是一个**能换的变量**（`TEST_DATABASE_URL`），否则你测的永远只是那一个环境。
> 36. **工具沉默 ≠ 没有问题**。`_is_unique_violation` 被内联后成了零调用者的死函数：basedpyright 报 0 errors（`reportUnusedFunction` 默认关闭），ruff 只从 `SIM103` 侧面提示「这里能写得更短」，**没有任何工具说「这个函数没人用」**。工具只回答被配置去问的问题。同源于判据 19「不报错 ≠ 起作用」。反过来的情形更常见：工具报错 ≠ 代码有问题（`--pythonpath` 指错 venv，凭空冒出 28 个「模块不存在」）。
> 37. **退出码不要猜，实测一次**。`pytest.exit("...")` 的默认退出码是 **2**（不是 0，也不是 4）—— 这个数决定安全闸会不会在 CI 里静默放过。另外 `uv run pytest | tail` 的 `$?` 是 **`tail` 的**，想看真值必须 `uv run pytest > /tmp/x.log 2>&1; echo $?`。凡是「靠退出码判断成败」的自动化，都要亲手 `echo $?` 验一次。

---

## 四、当前状态评估

- **已掌握**：基础语法、容器、函数、装饰器、OOP、模块、异常、生成器、推导式、pytest、打包 —— 全部有可运行代码为证。
- **已打通一条完整链路**：SQLAlchemy 异步 ORM + Alembic 迁移（双向可逆、跨 SQLite/PG 双方言）+ FastAPI 分层（models / store / api / orm / db 五层各管一件事）+ pytest 装配（conftest 一份、9 个测试文件、61 条、双库可换）。
- **相对薄弱**：类型标注高级用法（`ParamSpec`、overload）、`Protocol` 与结构化子类型的直觉、`__slots__` 这类性能向特性用得少。
- **新暴露的薄弱点**：跨方言调试（错误码 / 时区 / ACL 三处都要按方言分叉）、CI 与覆盖率（一条都没搭）。
- **学习习惯**：先问「用在什么场景」、追「为什么」、作业要 review、接受红-绿-红。

---

## 五、遗留事项

| 事项 | 状态 |
| --- | --- |
| ~~`models.py` 的 `_reject_empty_path`~~ | ✅ 已改为 `_reject_empty_patch` |
| ~~`test_list_requires_token` docstring~~ | ✅ 已改为「我们自己抛 401，不是框架兜的」（现在在 `tests/test_auth.py`） |
| `tests/__pycache__/` | 含已删文件的旧字节码（`test_api.*.pyc` / `test_pagination.*.pyc`），会让 `grep` 搜到不存在的符号。**整个目录可删**（pytest 会重建），未获许暂留 |
| ~~`app.py` 第 7 行 `Request` 导入~~ | ✅ 已修（`from fastapi import FastAPI, Request`；`JSONResponse` 一并统一到 `fastapi.responses`） |
| 第 15 课练习 | ✅ 12-08 完成：`priority` 1–5 / `?done=` 过滤 / 标题重复 409（全局 `@app.exception_handler`），31 passed |
| ~~`api.py` 第 21–24 行注释~~ | ✅ 已修（`dependency_overrides[get_store] = lambda: TodoStore()`） |
| `python_lab.egg-info/`（工程根） | 验证 `uv build` 时 setuptools 回退产生的残留，**可删**（未获许，暂留） |
| `dist/`（工程根） | `slugger` 的 whl + tar.gz。因 `uv build` 输出跟 cwd 走才落在这里；产物可随时重建 |
| `15-fastapi/todoapi/todo.db` | SQLite 文件，**未跟踪**。18 课起表结构由 Alembic 管（**5 条迁移**，head = `980328bcc0fc`），现有 7 列 / 2 索引 / 3 条实验数据。⚠️ `DateTime(timezone=True)` 在 SQLite 上是**空转**：DDL 仍是 `created_at DATETIME`，存的是无时区字符串。建议 `.gitignore` 加 `*.db`（未获许，暂留） |
| PG 实例（WSL，18.7） | `todo_dev`（开发库，`todo_user` 有历史 `GRANT CREATE`）/ `todo_test`（测试库，owner 已改为 `todo_user`）。DSN：`postgresql+asyncpg://todo_user:***@127.0.0.1:5432/<db>`。`todo_user` 无 `CREATEDB`，重建测试库仍需 sudo |
| `todo.db.old` / `todo.db.bak` / `todo.db.db` | 18 课接入 Alembic 时产生的三份备份，各 12288 字节、都是「7 条数据」的旧库（`todo.db.db` 是更早的笔误产物）。**内容已不需要**，**待你处置**，我未删 |
| ~~`ruff format` 待跑~~ | ✅ 已跑完（22 课后：19 files already formatted） |
| `13-pytext_copy/` | 文件名含 `calc/test_calc/conftest`，但 4 个文件都与 `13-pytest/` **不同** —— 是当时做 textstat 测试的实验副本。用途待确认，**不要贸然删** |
| `__pycache__` × 9 处 | 本机跑 pytest 产生的字节码缓存，可随时删，不影响源码 |

### 第 15 课练习的验收判据（✅ 12-08 全部达成）

```bash
uv run pytest -q                                    # 31 passed（原目标 ≥ 19）
uv run ruff check . && uv run ruff format --check .  # 全过
uvx basedpyright --pythonpath .venv/Scripts/python.exe --project . src tests
                                                    # 0 errors
```

外加人工判据（已兑现）：`priority` 删掉 `ge/le` → 3 条红；`create` 删掉查重 → 1 条红；`update` 删掉「排除自己」→ 1 条红；去掉全局 handler → 409 变 500。

> [!tip] 还该自查一条
> `grep -rn "print(" src/` 应为空 —— 曾出现两处 `print(err)` 调试残留，已清。

---

## 六、下一课候选

| 方向 | 说明 |
| --- | --- |
| **24 · 让迁移链进测试 + 覆盖率 + CI 矩阵（选定）** | 23 课留下了两个明确的债，都在「测试的边界」上：① 测试库是 `create_all` 直出的，**迁移链零覆盖**（`todo_test` 里查不到 `alembic_version` 表就是证据）—— 修法是把 fixture 改为跑 `alembic upgrade head`，顺带验证迁移链本身；② 没有覆盖率，不知道 61 条到底走过哪些分支。再加 CI：GitHub Actions 一个 job 跑 SQLite、一个跑 PG service，判据 35 才算真正闭环 |
| 24 · 后台任务与 lifespan | `BackgroundTasks`、`Depends(scope=...)`、`lifespan` 管 engine 的创建与销毁（现在 `db.py` 的 engine 是模块级全局，测试里靠 fixture 手动 `dispose`）。判据 13 的延伸：**全局状态的初始化时机本身就是个测试盲区** |
| 24 · 类型系统补课 | `Protocol` / overload / `ParamSpec` —— 笔记里自己标的薄弱点。切入点现成：22 课 `Select[TodoRow]` 那个错（判据 8 / 25 的第四次兑现），说明「泛型参数错了编译器会管，但你得先会读那句报错」 |
| 24 · 性能与事务边界 | 23 课实测 3.1s → 10.8s（3.4×），根因是 61 次 `drop_all + create_all` 每次走一轮 TCP。可以试「一次建库 + 每条测试事务回滚」，但 **store 每方法自己 commit**，得先想清楚怎么让事务边界可控 |

推荐 **让迁移链进测试 + CI 矩阵**，三个理由：

1. 它是 23 课唯一没关上的口子 —— 你现在**没有任何东西证明那 5 条迁移是对的**，只有你手动跑过的几次记忆
2. 它把判据 35（假绿第七形态）从「换一次环境」升级成「每次提交都换」—— 这才是可持续的
3. 它顺带解决「只有 SQLite 和 PG 两个手跑环境」的问题，以后加 MySQL 只是多一个 matrix 条目

> [!note] 23 课的性质：第一次「换环境」
> 16~20 改基础设施，21 加功能，22 只动测试，**23 换环境**。
> 这一课的特殊之处是：**生产代码几乎没动（3 处），但你在 PG 上得到的信息量比前七课加起来都多** —— 因为前七课的每一条结论，都建立在「SQLite 的行为等于契约的行为」这个从未被验证的假设上。
> 换库之后这个假设碎了一次：`ORDER BY` 的顺序、`timezone=True` 的语义、唯一冲突的错误码、`public` schema 的权限 —— 四个方向全部现原形。
> 所以「测试全绿」的准确含义只有一句：**在我跑过的那些环境里，我断言过的东西没被推翻。** 它不是一个关于代码的命题，是一个关于「我测过什么」的命题。
> 三种形态凑齐了，「分层到底是什么」这个问题才算真的答完：**分层不是让改动变少，是让每类改动只穿透它该穿透的那几层。**

---

## 七、新窗口开场白（可直接复制）

> 读 `D:\frontend\Code\Python\PROGRESS.md` 和 `D:\frontend\Code\Python\15-fastapi\todoapi` 的代码。
> 用 `py`（3.14.10），`python` 是 3.13.14 不许用；所有文件读写显式 `encoding="utf-8"`。
> 14~23 课已完成：`slugger` 打包、15 课三练习、16 课换 SQLite、17 课全面异步化、
> 18 课接入 Alembic（`create_all` 已从**生产路径**退场）、19 课把 `owner`/`due_date` 接进 API、
> 20 课收紧 pydantic 校验（`extra="forbid"` / 去空白 / 空 PATCH 拒绝 / `AwareDatetime`）、
> 21 课加鉴权 + 分页（`HTTPBearer` + `Depends(get_current_user)` + `limit/offset`）、
> 22 课测试重组（633 行 1 文件 → 9 文件，61 条不变，生产代码 0 改动）、
> 23 课换 Postgres（**5 条迁移**、`batch_alter_table` + `postgresql_using`、错误判据按方言分叉）。
> 当前：SQLite 61 passed（3.1s）/ PG 61 passed（10.8s）/ ruff 全过 / basedpyright 0 errors /
> `alembic check` 无差异 / head = `980328bcc0fc`。
> 注意：basedpyright 的 `--pythonpath` 必须指 `D:\frontend\Code\Python\.venv\Scripts\python.exe`
> （venv 在仓库根，不在 `15-fastapi/todoapi`）；PG 的测试库是 `todo_test`。
> 我要继续讲第 24 课：**让迁移链进测试 + 覆盖率 + CI 矩阵**（验证判据 35、补齐 23 课留的债）。
