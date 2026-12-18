"""Keep standalone investment policy history independently of allocation models."""

from alembic import op
import sqlalchemy as sa

revision = "0005"
down_revision = "0004"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_index("ix_model_owner", "planner_client_portfolio", ["registry_id", "id"], unique=True)
    op.create_table(
        "planner_client_ips",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("registry_id", sa.Integer(), sa.ForeignKey("client_registry.id"), nullable=False),
        sa.Column("portfolio_id", sa.Integer()),
        sa.Column("pdf_sha256", sa.String(), unique=True, nullable=False),
        sa.Column("created_on", sa.Date(), nullable=False),
        sa.Column("goals", sa.String()),
        sa.Column("base_currency", sa.String()),
        sa.Column("restrictions", sa.String()),
        sa.Column("investment_profile", sa.String()),
        sa.ForeignKeyConstraint(
            ["registry_id", "portfolio_id"],
            ["planner_client_portfolio.registry_id", "planner_client_portfolio.id"],
        ),
    )


def downgrade() -> None:
    raise RuntimeError("Restore a backup to avoid losing policy history")
