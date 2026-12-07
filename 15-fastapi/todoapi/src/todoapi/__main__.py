"""启动开发服务器。

三种等价方式（都指向同一个 app）：
    todoapi                              （[project.scripts] 生成的命令）
    python -m todoapi                    （靠这个文件名）
    uvicorn todoapi.app:app --reload     （直接调 uvicorn）
"""

import uvicorn


def run() -> None:
    uvicorn.run("todoapi.app:app", host="127.0.0.1", port=8000, reload=True)


if __name__ == "__main__":
    run()
