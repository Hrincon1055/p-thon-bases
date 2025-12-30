def require_auth(func):
    def wrapper(user):
        if user.lower() == "admin":
            return func(user)
        else:
            return "Access denied"

    return wrapper


def admin_dashboard(user):
    return f"Welcome to the admin dashboard, {user}!"


admin_view_dashboard = require_auth(admin_dashboard)
print(admin_view_dashboard("admin"))
print(admin_view_dashboard("guest"))
