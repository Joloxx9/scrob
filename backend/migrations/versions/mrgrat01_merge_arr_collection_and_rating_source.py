"""join the fork's arr collection sync with upstream's rating source

Upstream added ratingsource after uilang; the fork's head is arrcol01. Both
touch different tables, so this revision only joins the two heads so that
`alembic upgrade head` keeps working.

Revision ID: mrgrat01
Revises: arrcol01, ratingsource
Create Date: 2026-11-29
"""

revision = "mrgrat01"
down_revision = ("arrcol01", "ratingsource")
branch_labels = None
depends_on = None


def upgrade() -> None:
    pass


def downgrade() -> None:
    pass
