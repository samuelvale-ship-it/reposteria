import pymysql

# Importante: instalamos el "MySQLdb" shim ANTES de que SQLAlchemy cree el engine.
# (Aunque usemos SQLite por defecto, esto evita sorpresas cuando el usuario elija MySQL.)
pymysql.install_as_MySQLdb()

from flask import Flask
from config import Config
from .extensions import db, login_manager, admin, migrate

def create_app():
    app = Flask (__name__)
    app.config.from_object(Config)
    
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    
    admin.init_app(app)

    # Importamos modelos/vistas luego de inicializar extensiones para evitar
    # imports circulares.
    from .models import User  # noqa: F401
    from .admin import configuracion_admin
    from .auth import auth_bp
    from .cli import register_cli

    # Registrar vistas del admin requiere app context (db.session).
    with app.app_context():
        configuracion_admin()
    app.register_blueprint(auth_bp)

    # Comandos útiles (seed-admin, etc.)
    register_cli(app)
    return app
