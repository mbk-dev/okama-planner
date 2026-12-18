"""Store named portfolio models independently of financial plans."""

from alembic import op
import sqlalchemy as sa

revision = "0004"
down_revision = "0003"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "planner_client_portfolio",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("registry_id", sa.Integer(), sa.ForeignKey("client_registry.id"), nullable=False),
        sa.Column("label", sa.String(), nullable=False),
        sa.Column("payload", sa.JSON(), nullable=False),
        sa.UniqueConstraint("registry_id", "label"),
    )


def downgrade() -> None:
    raise RuntimeError("Restore a backup to avoid losing client portfolios")
