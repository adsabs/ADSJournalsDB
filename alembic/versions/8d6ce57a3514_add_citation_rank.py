"""add master.masterid foreign key constraint on titlehistory.successor_masterid

Revision ID: 8d6ce57a3514
Revises: 883ea1acd79f
Create Date: 2026-12-17 20:00:00.000000

"""
from alembic import op
from adsputils import UTCDateTime, get_date
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision = '8d6ce57a3514'
down_revision = '883ea1acd79f'
branch_labels = None
depends_on = None


def upgrade():

    for table in ['master', 'master_hist']:
        with op.batch_alter_table(table) as batch_op:
            batch_op.add_column(sa.Column("citation_rank", sa.Integer))

def downgrade():

    for table in ['master', 'master_hist']:
        with op.batch_alter_table(table) as batch_op:
            batch_op.drop_column("citation_rank")

# end of alembic migration
