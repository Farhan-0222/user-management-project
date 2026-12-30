"""add user_id to tasks

Revision ID: 363e81fef90e
Revises: 
Create Date: 2026-12-23 12:23:37.988056

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '363e81fef90e'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:

    op.create_table(
        'user_table',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('name', sa.String(), nullable=True),
        sa.Column('username', sa.String(), nullable=False),
        sa.Column('email', sa.String(), nullable=True),
        sa.Column('hash_password', sa.String(), nullable=False),
        sa.PrimaryKeyConstraint('id')
    )

    op.add_column(
        'user_tasks',
        sa.Column('user_id', sa.Integer(), nullable=True)
    )

    op.create_foreign_key(
        'fk_user_tasks_user_id_user_table',
        'user_tasks',
        'user_table',
        ['user_id'],
        ['id'],
        ondelete='CASCADE'
    )

def downgrade() -> None:

    op.drop_constraint(
        'fk_user_tasks_user_id_user_table',
        'user_tasks',
        type_='foreignkey'
    )

    op.drop_column('user_tasks', 'user_id')

    op.drop_table('user_table')
    # ### end Alembic commands ###
