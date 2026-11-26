# Python Code

A Python learning project containing example code and exercises for core concepts such as Python basics, sequences, dictionaries and sets, control flow, functions, decorators, classes, and modules.

## Project Structure

```
python-code/
├── 01-basics/          # Python Basics
│   ├── 01_probe.py     # Basic Concept Exploration
│   ├── 01_probe_copy.py
│   └── practice_02.py  # Basic Exercises
├── 02-sequences/       # Sequences (Lists, Tuples)
│   ├── 01_probe_sequences.py
│   ├── 01_probe_sequences_copy.py
│   └── practice_02.py
├── 03-dicts-sets/      # Dictionaries and Sets
│   ├── 01_probe_dicts.py
│   ├── 01_probe_dicts_copy.py
│   └── practice_03.py
├── 04-control/         # Control Flow
│   ├── 01_probe_control.py
│   ├── 01_probe_control_copy.py
│   └── practice_04.py
├── 05-functions/       # Functions
│   ├── 01_probe_functions.py
│   ├── 01_probe_functions_copy.py
│   └── practice_05.py
├── 06-decorators/      # Decorators
│   ├── 01_probe_decorators.py
│   ├── 01_probe_decorators_copy.py
│   └── practice_06.py
├── 07-classes/         # Classes and OOP
│   ├── 01_probe_classes.py
│   ├── 01_probe_classes.copy.py
│   └── practice_07.py
├── 08-modules/         # Modules and Packages
│   ├── 01_probe_modules.py
│   ├── 01_probe_modules_copy.py
│   ├── demo_name_guard.py
│   └── mypkg/          # Example Package
│       ├── __init__.py
│       ├── models.py
│       └── utils.py
├── demo/               # Demo Code
└── pyproject.toml      # Project Configuration
```

## Content Covered

- **Basics**: Variable binding, type annotations, truthiness testing, string formatting, identity operations
- **Sequences**: Slicing, sorting, tuples, unpacking, shallow copy
- **Dictionaries and Sets**: Access, counting, iteration, comprehensions
- **Control Flow**: Conditional expressions, loops, enumeration, match statements
- **Functions**: Mutable default arguments, variadic arguments, scope, lambda, parameter types
- **Decorators**: Decorator principles, `functools.wraps`, parameterized decorators, timers
- **Classes**: Initialization, private attributes, class attributes, `dataclass`, abstract classes, properties, MRO
- **Modules**: Import mechanisms, `__name__` guard, relative imports, package structure

## How to Run

Ensure Python 3.10+ is installed:

```bash
# Run probe files
python 01-basics/01_probe.py
python 02-sequences/01_probe_sequences.py

# Run exercise files
python 01-basics/practice_02.py
python 05-functions/practice_05.py
```

## Exercise Instructions

The `practice_XX.py` file in each chapter contains exercises for that topic; complete and verify them on your own.

## Dependencies

The project uses `uv` to manage dependencies, which can be installed via the following commands:

```bash
pip install uv
uv sync
```