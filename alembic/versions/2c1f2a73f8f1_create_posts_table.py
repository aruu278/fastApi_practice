"""create posts table

Revision ID: 2c1f2a73f8f1
Revises: 
Create Date: 2026-06-30 09:57:43.355400

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '2c1f2a73f8f1'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table('Posts',sa.Column('id',sa.Integer(),nullable=False,primary_key=True),
                    sa.Column('title',sa.String(),nullable=False))
    pass
                                                                                            

def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table('Posts')
    pass
