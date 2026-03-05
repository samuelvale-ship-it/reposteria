"""Configuración de la app.

Para que el proyecto funcione sin depender de un MySQL local, se usa SQLite por
defecto.

Si querés usar MySQL (u otro motor), seteá la variable de entorno DATABASE_URL
con la URL de SQLAlchemy.

Ejemplos:
  DATABASE_URL=mysql+pymysql://root:@localhost:3306/db_reposteria
  DATABASE_URL=sqlite:///app.db
"""

import os


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "clave_secreta_123")
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL", "sqlite:///app.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
