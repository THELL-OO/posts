"""add content column to posts table

Revision ID: ac5a0e8d9619
Revises: f59cfe6ae40d
Create Date: 2026-05-04 08:51:48.508780

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'ac5a0e8d9619'
down_revision: Union[str, Sequence[str], None] = 'f59cfe6ae40d'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('posts', sa.Column('content', sa.String(), nullable=False))
    pass


def downgrade() -> None:
    op.drop_column('posts', 'content')
    pass
