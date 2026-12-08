"""Remove asset management, statistics and vendor contact data.

Drops the asset tables (assets, asset_history, categories, departments) and
vendor_contacts, their attachment rows, and the removed menu keys from users,
menu visibility settings and sidebar labels.

This deletes data permanently. Take and verify a database backup before
running it. The downgrade cannot bring the data back and is refused.

Revision ID: 20261208_0051
Revises: 20261006_0050
"""

from alembic import op
import sqlalchemy as sa


revision = "20261208_0051"
down_revision = "20261006_0050"
branch_labels = None
depends_on = None

REMOVED_MENU_PERMISSIONS = ("assets", "vendor_contacts", "vendor-contacts", "statistics", "stats")
REMOVED_MENU_KEYS = ("assets", "vendor_contacts", "excel_management", "statistics")
REMOVED_ATTACHMENT_ENTITY_TYPES = ("asset", "vendor_contact")


def upgrade():
    connection = op.get_bind()

    connection.execute(
        sa.text("DELETE FROM attachments WHERE entity_type::text IN :types").bindparams(
            sa.bindparam("types", expanding=True)
        ),
        {"types": list(REMOVED_ATTACHMENT_ENTITY_TYPES)},
    )

    op.execute("DROP TABLE IF EXISTS asset_history")
    op.execute("DROP TABLE IF EXISTS assets")
    op.execute("DROP TABLE IF EXISTS categories")
    op.execute("DROP TABLE IF EXISTS departments")
    op.execute("DROP TABLE IF EXISTS vendor_contacts")
    op.execute("DROP TYPE IF EXISTS asset_action_type")
    op.execute("DROP TYPE IF EXISTS asset_status")

    rows = connection.execute(sa.text("SELECT id, menu_permissions FROM users")).fetchall()
    update_users = sa.text(
        "UPDATE users SET menu_permissions = :permissions WHERE id = :user_id"
    ).bindparams(sa.bindparam("permissions", type_=sa.JSON()))
    for user_id, permissions in rows:
        if not isinstance(permissions, list):
            continue
        kept = [value for value in permissions if value not in REMOVED_MENU_PERMISSIONS]
        if kept != permissions:
            connection.execute(update_users, {"permissions": kept, "user_id": user_id})

    op.alter_column("users", "menu_permissions", server_default='["dashboard"]')

    for table in ("menu_visibility_settings", "sidebar_menu_labels"):
        connection.execute(
            sa.text(f"DELETE FROM {table} WHERE menu_key IN :keys").bindparams(
                sa.bindparam("keys", expanding=True)
            ),
            {"keys": list(REMOVED_MENU_KEYS)},
        )


def downgrade():
    raise RuntimeError(
        "20261208_0051 permanently deleted asset and vendor contact data. "
        "Restore the database backup taken before the upgrade instead of downgrading."
    )
