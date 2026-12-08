"""ASGI 应用装配 —— 唯一有「副作用」的文件。

uvicorn 要的就是这个 app 对象：
    uvicorn todoapi.app:app
"""

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from . import __version__
from .api import router
from .store import TodoTitleExistsError

app = FastAPI(
    title="Todo API",
    version=__version__,
    description="第十五课示例：带运行时校验、带测试的最小 REST API",
)

app.include_router(router)


@app.get("/health", tags=["meta"])
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.exception_handler(TodoTitleExistsError)
async def title_exists_handler(request: Request, exc: TodoTitleExistsError) -> JSONResponse:
    return JSONResponse(status_code=409, content={"detail": str(exc)})
