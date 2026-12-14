"""use timestamptz

Revision ID: 980328bcc0fc
Revises: 33e29eb786cc
Create Date: 2026-12-14 11:43:20.837384

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision: str = "980328bcc0fc"
down_revision: Union[str, Sequence[str], None] = "33e29eb786cc"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    with op.batch_alter_table("todos") as batch_op:
        batch_op.alter_column(
            "created_at",
            existing_type=sa.DateTime(),
            type_=sa.DateTime(timezone=True),
            existing_nullable=False,
            # naive → timestamptz 时，明确「原来的值当 UTC 解释」，不依赖 session 时区。
            # 只有 PG 方言会读这个参数，SQLite 会忽略它。
            postgresql_using="created_at AT TIME ZONE 'UTC'",
        )
        batch_op.alter_column(
            "due_date",
            existing_type=sa.DateTime(),
            type_=sa.DateTime(timezone=True),
            existing_nullable=True,
            postgresql_using="due_date AT TIME ZONE 'UTC'",
        )


def downgrade() -> None:
    """Downgrade schema."""
    with op.batch_alter_table("todos") as batch_op:
        batch_op.alter_column(
            "due_date",
            existing_type=sa.DateTime(timezone=True),
            type_=sa.DateTime(),
            existing_nullable=True,
        )
        batch_op.alter_column(
            "created_at",
            existing_type=sa.DateTime(timezone=True),
            type_=sa.DateTime(),
            existing_nullable=False,
        )
