"""protect order data

Revision ID: 3b1860b40cd4
Revises: 
Create Date: 2026-12-18 22:41:49.639273

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '3b1860b40cd4'
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    op.create_check_constraint(
        "ck_products_stock_nonnegative",
        "products",
        "stock >= 0"
    )

def downgrade():
    op.drop_constraint(
        "ck_products_stock_nonnegative",
        "products",
        type_="check"
    )
