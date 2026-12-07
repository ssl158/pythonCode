"""Pydantic 模型 —— 请求体和响应体的「形状契约」。

和第七课的 @dataclass 最关键的区别：
    dataclass  只是生成 __init__ / __repr__ / __eq__，【不校验】
    BaseModel  在【运行时】校验，类型不对直接 422

这就是第一课那句「注解是便签」被换成「门禁」的地方。
"""

from datetime import datetime

from pydantic import BaseModel, Field


class TodoCreate(BaseModel):
    """POST 的请求体。"""

    title: str = Field(min_length=1, max_length=100, description="待办标题")
    done: bool = False
    priority: int = Field(default=3, ge=1, le=5)


class TodoUpdate(BaseModel):
    """PATCH 的请求体 —— 全部可选，只改传了的字段。"""

    title: str | None = Field(default=None, min_length=1, max_length=100)
    done: bool | None = None
    priority: int | None = Field(default=None, ge=1, le=5)


class Todo(BaseModel):
    """对外的完整形状（响应体）。"""

    id: int
    title: str
    done: bool
    created_at: datetime
    priority: int
