"""Add allergens to users

Revision ID: b3a7f9c2d1e4
Revises: 5f2a1b3c4d5e
Create Date: 2026-02-05 00:00:00.000000

"""
from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = 'b3a7f9c2d1e4'
down_revision = '5f2a1b3c4d5e'
branch_labels = None
depends_on = None


def upgrade():
    with op.batch_alter_table('users', schema=None) as batch_op:
        batch_op.add_column(sa.Column('allergens', sa.Text(), nullable=False, server_default='[]'))


def downgrade():
    with op.batch_alter_table('users', schema=None) as batch_op:
        batch_op.drop_column('allergens')
