"""create phone number for user col

Revision ID: bfc69b505583
Revises: aeff25f89db0
Create Date: 2026-06-13 02:03:39.677189

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'bfc69b505583'
down_revision: Union[str, None] = 'aeff25f89db0'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Add the 'phone_number' column to the 'users' table
    op.add_column('users', sa.Column('phone_number',
                  sa.String(length=15), nullable=True))


def downgrade() -> None:
    # Remove the 'phone_number' column from the 'users' table
    op.drop_column('users', 'phone_number')
