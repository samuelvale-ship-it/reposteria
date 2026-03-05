from flask_login import current_user
from flask import redirect, url_for 
from flask_admin.contrib.sqla import ModelView
from .extensions import admin, db
from .models import User, Producto
class SecurityModelView(ModelView):
    column_exclude_list = ["password"]
   
    def is_accessible(self):
        return current_user.is_authenticated

    def inaccessible_callback(self, name, **kwargs):
        return redirect(url_for("auth.login"))
    
    
def configuracion_admin():
    # Evita registrar vistas duplicadas cuando Flask corre en debug con reloader.
    existing = {type(v).__name__ + ":" + getattr(getattr(v, "model", None), "__name__", "") for v in getattr(admin, "_views", [])}

    if "SecurityModelView:User" not in existing:
        admin.add_view(SecurityModelView(User, db.session))
    if "SecurityModelView:Producto" not in existing:
        admin.add_view(SecurityModelView(Producto, db.session))