"""路由层 —— 只做 HTTP 相关的事：解析、校验、状态码、异常映射。

注意 `@router.get(...)` 这种写法：**它是第六课那个装饰器**，运行时真的执行，
把「路径 → 函数」登记进路由表。它不是 TS 那种编译期标记。
"""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, status

from .auth import CurrentUser
from .models import Todo, TodoCreate, TodoUpdate
from .store import TodoNotFoundError, TodoStore

router = APIRouter(prefix="/todos", tags=["todos"])

_store = TodoStore()


def get_store() -> TodoStore:
    """依赖注入的入口。

    单独抽成函数（而不是直接用模块级 _store），是为了让测试能整体替换：
        app.dependency_overrides[get_store] = lambda: TodoStore()
    """
    return _store


# 下面每个路由都写 store: StoreDep，FastAPI 就自动调 get_store() 并把结果传进来。
StoreDep = Annotated[TodoStore, Depends(get_store)]


@router.get("", response_model=list[Todo])
async def list_todos(
    store: StoreDep,
    user: CurrentUser,
    done: bool | None = None,
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
    offset: Annotated[int, Query(ge=0)] = 0,
) -> list[Todo]:
    return await store.list_all(user, done=done, limit=limit, offset=offset)


@router.post("", response_model=Todo, status_code=status.HTTP_201_CREATED)
async def create_todo(data: TodoCreate, user: CurrentUser, store: StoreDep) -> Todo:
    return await store.create(data, user)


@router.get("/{todo_id}", response_model=Todo)
async def get_todo(todo_id: int, user: CurrentUser, store: StoreDep) -> Todo:
    try:
        return await store.get(todo_id, user)
    except TodoNotFoundError as err:
        # 把「存储层的异常」翻译成「HTTP 层的状态码」。
        # 两个世界各说各话，翻译只在这一层发生 —— 第九课的 raise ... from。
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"todo {todo_id} 不存在",
        ) from err


@router.patch("/{todo_id}", response_model=Todo)
async def update_todo(todo_id: int, user: CurrentUser, data: TodoUpdate, store: StoreDep) -> Todo:
    try:
        return await store.update(todo_id, data, user)
    except TodoNotFoundError as err:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"todo {todo_id} 不存在",
        ) from err


@router.delete("/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_todo(todo_id: int, user: CurrentUser, store: StoreDep) -> None:
    try:
        await store.delete(todo_id, user)
    except TodoNotFoundError as err:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"todo {todo_id} 不存在",
        ) from err
