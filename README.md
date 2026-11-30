# Python Code

Python 学习项目，包含 Python 基础知识、序列、字典与集合、控制流、函数、装饰器、类和模块等核心概念的示例代码和练习。

## 项目结构

```
python-code/
├── 01-basics/          # Python 基础
│   ├── 01_probe.py     # 基础概念探索
│   ├── 01_probe_copy.py
│   └── practice_02.py  # 基础练习
├── 02-sequences/       # 序列（列表、元组）
│   ├── 01_probe_sequences.py
│   ├── 01_probe_sequences_copy.py
│   └── practice_02.py
├── 03-dicts-sets/      # 字典与集合
│   ├── 01_probe_dicts.py
│   ├── 01_probe_dicts_copy.py
│   └── practice_03.py
├── 04-control/         # 控制流
│   ├── 01_probe_control.py
│   ├── 01_probe_control_copy.py
│   └── practice_04.py
├── 05-functions/       # 函数
│   ├── 01_probe_functions.py
│   ├── 01_probe_functions_copy.py
│   └── practice_05.py
├── 06-decorators/      # 装饰器
│   ├── 01_probe_decorators.py
│   ├── 01_probe_decorators_copy.py
│   └── practice_06.py
├── 07-classes/         # 类与面向对象
│   ├── 01_probe_classes.py
│   ├── 01_probe_classes.copy.py
│   └── practice_07.py
├── 08-modules/         # 模块与包
│   ├── 01_probe_modules.py
│   ├── 01_probe_modules_copy.py
│   ├── demo_name_guard.py
│   ├── practice_08.py
│   └── mypkg/          # 示例包
│       ├── __init__.py
│       ├── models.py
│       └── utils.py
├── 09-errors-io/       # 异常处理与文件IO
│   ├── 01_probe_errors.py
│   ├── 01_probe_errors_copy.py
│   └── practice_09.py
├── demo/               # 演示代码
└── pyproject.toml      # 项目配置
```

## 内容涵盖

- **基础**：变量绑定、类型注解、真值判断、字符串格式化、身份运算
- **序列**：切片、排序、元组、解包、浅拷贝
- **字典与集合**：访问、计数、迭代、推导式
- **控制流**：条件表达式、循环、枚举、匹配语句
- **函数**：可变默认参数、可变参数、作用域、lambda、参数类型
- **装饰器**：装饰器原理、functools.wraps、带参数装饰器、计时器
- **类**：初始化、私有属性、类属性、dataclass、抽象类、属性、MRO
- **模块**：导入机制、__name__ 守卫、相对导入、包结构
- **异常与IO**：异常捕获、自定义异常、上下文管理器、文件读写、JSON处理

## 运行方式

确保已安装 Python 3.10+：

```bash
# 运行探针文件
python 01-basics/01_probe.py
python 02-sequences/01_probe_sequences.py
python 09-errors-io/01_probe_errors.py

# 运行练习文件
python 01-basics/practice_02.py
python 05-functions/practice_05.py
python 09-errors-io/practice_09.py
```

## 练习说明

每个章节的 `practice_XX.py` 文件包含该主题的练习题，可自行完成并验证。

## 依赖

项目使用 uv 管理依赖，可通过以下命令安装：

```bash
pip install uv
uv sync
```