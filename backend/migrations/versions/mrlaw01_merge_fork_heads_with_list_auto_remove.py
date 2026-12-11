"""join the fork's head with upstream's list auto-removal

Upstream added listautowatch after spoilers; the fork's head is mrgrat01.
They touch different columns and tables, so this revision only joins the
two heads so that `alembic upgrade head` keeps working.

Revision ID: mrlaw01
Revises: mrgrat01, listautowatch
Create Date: 2026-12-11
"""

revision = "mrlaw01"
down_revision = ("mrgrat01", "listautowatch")
branch_labels = None
depends_on = None


def upgrade() -> None:
    pass


def downgrade() -> None:
    pass
