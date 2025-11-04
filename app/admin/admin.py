from fastapi import FastAPI
from sqladmin import Admin

from app.admin.auth import authentication_backend

from app.admin.admin_views import (
    UserAdmin
)
from app.core.database import engine


def setup_admin(app: FastAPI):
    admin = Admin(
        app=app, engine=engine, authentication_backend=authentication_backend, base_url="/admin"
    )

    admin.add_view(UserAdmin)
