from sqladmin import ModelView

from app.models.user import User

class UserAdmin(ModelView, model=User):
    column_list = [User.id, User.email]
    name = "User"
    name_plural = "Users"
    icon = "fa fa-user"
    form_excluded_columns = ["created_at", "updated_at"]

    column_searchable_list = [User.email]