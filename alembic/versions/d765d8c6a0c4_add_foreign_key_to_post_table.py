"""add foreign key to post table

Revision ID: d765d8c6a0c4
Revises: 0925fc4eebaf
Create Date: 2026-06-30 11:17:59.005156

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'd765d8c6a0c4'
down_revision: Union[str, Sequence[str], None] = '0925fc4eebaf'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('Posts',sa.Column('owner_id',sa.Integer(),nullable=False))
    op.create_foreign_key('post_users_fk',source_table="Posts",referent_table="Users",local_cols=['owner_id'],remote_cols=["id"],ondelete="CASCADE")
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_constraint('post_users_fk',table_name="Posts")
    op.drop_column("Posts","owner_id")
    pass

