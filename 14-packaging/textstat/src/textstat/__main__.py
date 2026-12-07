"""让 `python -m textstat` 能直接跑。

区别：
    python -m textstat            找到这个文件 → 执行它
    python src/textstat/__init__.py   直接跑包，相对导入会炸

约定：__main__.py 只做「转接」，真正的逻辑在 cli.main 里。
"""

import sys

from .cli import main

if __name__ == "__main__":
    sys.exit(main())
