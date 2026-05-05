"""add user table

Revision ID: 658b3746df28
Revises: ac5a0e8d9619
Create Date: 2026-05-04 08:58:28.455095

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '658b3746df28'
down_revision: Union[str, Sequence[str], None] = 'ac5a0e8d9619'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table('users',
                     sa.Column('id', sa.Integer(), nullable=False), 
                     sa.Column('email', sa.String(), nullable=False),
                     sa.Column('password', sa.String(), nullable=False),
                     sa.Column('created_at', sa.TIMESTAMP(timezone=True),
                               server_default=sa.text('now()'), nullable=False),
                     sa.PrimaryKeyConstraint('id'),
                     sa.UniqueConstraint('email')
                     )
    pass


def downgrade() -> None:
    op.drop_table('users')
    pass
