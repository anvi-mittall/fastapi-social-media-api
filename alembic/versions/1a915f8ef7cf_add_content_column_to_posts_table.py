"""add content column to posts table

Revision ID: 1a915f8ef7cf
Revises: 77802e3b0fae
Create Date: 2026-12-30 12:13:10.846827

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '1a915f8ef7cf'
down_revision: Union[str, Sequence[str], None] = '77802e3b0fae'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('posts', sa.Column('content', sa.String(), nullable=False))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('posts', 'content')
    pass
