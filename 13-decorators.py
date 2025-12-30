def require_auth(func):
    def wrapper(user):
        if user.lower() == "admin":
            return func(user)
        else:
            return "Access denied"

    return wrapper


@require_auth
def admin_dashboard(user):
    return f"Welcome to the admin dashboard, {user}!"


print(admin_dashboard("admin"))
print(admin_dashboard("guest"))
