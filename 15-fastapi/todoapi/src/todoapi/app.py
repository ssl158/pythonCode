"""ASGI 应用装配 —— 唯一有「副作用」的文件。

uvicorn 要的就是这个 app 对象：
    uvicorn todoapi.app:app
"""

from fastapi import FastAPI

from . import __version__
from .api import router

app = FastAPI(
    title="Todo API",
    version=__version__,
    description="第十五课示例：带运行时校验、带测试的最小 REST API",
)

app.include_router(router)


@app.get("/health", tags=["meta"])
def health() -> dict[str, str]:
    return {"status": "ok"}
