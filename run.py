"""Punto de entrada.

Recomendado (con migraciones):
  $env:FLASK_APP = "run.py"            # PowerShell
  python -m flask db upgrade
  python -m flask seed-admin --username admin --password admin
  python -m flask run --debug

También podés ejecutar:
  python run.py
"""

from app import create_app

app = create_app()


if __name__ == "__main__":
    app.run(debug=True)