"""add_description_to_test_table

Revision ID: 67614161254e
Revises: ac9ec49a5359
Create Date: 2026-04-14 14:09:01.528107

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '67614161254e'
down_revision: Union[str, Sequence[str], None] = 'ac9ec49a5359'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column("test_table", sa.Column("description", sa.Text, nullable=True))


def downgrade() -> None:
    op.drop_column("test_table", "description")
