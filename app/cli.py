from __future__ import annotations

import click
from flask import Flask

from .extensions import db
from .models import User


def register_cli(app: Flask) -> None:
    """Registra comandos de Flask CLI."""

    @app.cli.command("seed-admin")
    @click.option("--username", default="admin", show_default=True)
    @click.option("--password", default="admin", show_default=True)
    def seed_admin(username: str, password: str) -> None:
        """Crea/actualiza el usuario admin.

        Uso:
          flask seed-admin --username admin --password admin
        """

        u = User.query.filter_by(username=username).first()
        if not u:
            u = User(username=username, role="admin")
            db.session.add(u)

        u.set_password(password)
        db.session.commit()
        click.echo(f"ok: usuario '{username}' listo (role=admin)")
