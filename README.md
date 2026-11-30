# Python Code

Python 学习项目，包含 Python 基础知识、序列、字典与集合、控制流、函数、装饰器、类和模块等核心概念的示例代码和练习。

## 项目结构

```
python-code/
├── 01-basics/          # Python 基础
├── 02-sequences/       # 序列（列表、元组）
├── 03-dicts-sets/      # 字典与集合
├── 04-control/         # 控制流
├── 05-functions/       # 函数
├── 06-decorators/      # 装饰器
├── 07-classes/         # 类与面向对象
├── 08-modules/         # 模块与包
├── 09-errors-io/       # 异常处理与文件IO
├── 10-iterators/       # 迭代器与生成器
├── 11-comprehensions/  # 推导式
├── demo/               # 演示代码
└── pyproject.toml      # 项目配置
```

## 内容涵盖

| 章节 | 主题 |
|------|------|
| 01-basics | 变量绑定、类型注解、真值判断、字符串格式化、身份运算 |
| 02-sequences | 切片、排序、元组、解包、浅拷贝 |
| 03-dicts-sets | 访问、计数、迭代、集合操作、推导式 |
| 04-control | 条件表达式、循环、枚举、匹配语句 |
| 05-functions | 可变默认参数、可变参数、作用域、lambda、参数类型 |
| 06-decorators | 装饰器原理、functools.wraps、带参数装饰器、计时器 |
| 07-classes | 初始化、私有属性、类属性、dataclass、抽象类、属性、MRO |
| 08-modules | 导入机制、__name__ 守卫、相对导入、包结构 |
| 09-errors-io | 异常捕获、自定义异常、上下文管理器、文件读写、JSON处理 |
| 10-iterators | 迭代器协议、自定义迭代器、生成器、itertools |
| 11-comprehensions | 列表/字典/集合推导式、嵌套推导式、walrus 运算符 |

## 运行方式

确保已安装 Python 3.10+：

```bash
# 运行探针文件（概念演示）
python 01-basics/01_probe.py
python 02-sequences/01_probe_sequences.py
python 09-errors-io/01_probe_errors.py
python 10-iterators/01_probe_generators.py

# 运行练习文件
python 01-basics/practice_02.py
python 05-functions/practice_05.py
python 07-classes/practice_07.py
python 10-iterators/practice_10.py
```

## 练习说明

每个章节的 `practice_XX.py` 文件包含该主题的练习题，可自行完成并验证答案。

## 依赖

项目使用 uv 管理依赖：

```bash
# 安装 uv（如未安装）
pip install uv

# 同步依赖
uv sync
```

## 目录说明

- `probe` 文件：用于探索和演示各知识点的示例代码
- `practice_XX.py`：各章节的练习题
- `mypkg/`、`practice_08_pkg/`：示例 Python 包
- `demo/`：额外的演示代码