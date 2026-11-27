"""precargar tipos

Revision ID: 2c9ae3c7540c
Revises: 1d036fc6b81a
Create Date: 2026-11-27 16:49:51.291120

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '2c9ae3c7540c'
down_revision: Union[str, Sequence[str], None] = '1d036fc6b81a'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.execute("""
        INSERT INTO tipo (id, nombre) VALUES
        ('94e85118-6a4f-497f-95e3-cef9afcf8053', 'Circuito'),
        ('7aaf7d69-8466-4774-891a-46ea0edb4c9d', 'Pesas'),
        ('6c843b40-b55a-473e-bbf7-4214a49bf361', 'Judo');
    """)


def downgrade() -> None:
    op.execute("DELETE FROM tipo;")
