"""Pydantic 模型 —— 请求体和响应体的「形状契约」。

和第七课的 @dataclass 最关键的区别：
    dataclass  只是生成 __init__ / __repr__ / __eq__，【不校验】
    BaseModel  在【运行时】校验，类型不对直接 422

这就是第一课那句「注解是便签」被换成「门禁」的地方。
"""

from datetime import datetime
from typing import Annotated

from pydantic import (
    AwareDatetime,
    BaseModel,
    ConfigDict,
    Field,
    FutureDatetime,
    model_validator,
)

FutureAwareDatetime = Annotated[AwareDatetime, FutureDatetime]


class TodoCreate(BaseModel):
    """POST 的请求体。"""

    model_config = ConfigDict(
        extra="forbid",  # 多余字段 → 422，而不是静默丢弃
        str_strip_whitespace=True,  # 所有 str 字段自动剥首尾空白
    )

    title: str = Field(min_length=1, max_length=100, description="待办标题")
    done: bool = False
    priority: int = Field(default=3, ge=1, le=5)
    due_date: FutureAwareDatetime | None = None


class TodoUpdate(BaseModel):
    """PATCH 的请求体 —— 全部可选，只改传了的字段。"""

    model_config = ConfigDict(
        extra="forbid",  # 多余字段 → 422，而不是静默丢弃
        str_strip_whitespace=True,  # 所有 str 字段自动剥首尾空白
    )

    title: str | None = Field(default=None, min_length=1, max_length=100)
    done: bool | None = None
    priority: int | None = Field(default=None, ge=1, le=5)
    due_date: AwareDatetime | None = None

    @model_validator(mode="after")
    def _reject_empty_patch(self) -> TodoUpdate:
        """PATCH 一个空对象时无意义请求 -- 让它 422, 而不是 200 什么都不做"""
        if not self.model_fields_set:
            raise ValueError("至少要提供一个要修改的字段")
        return self


class Todo(BaseModel):
    """对外的完整形状（响应体）。"""

    id: int
    title: str
    done: bool
    created_at: datetime
    priority: int
    due_date: datetime | None  # 输出契约：可空，必须显式声明
    owner: str  # 必填，不给默认值
