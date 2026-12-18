import pathlib
p = pathlib.Path("accounts/admin.py")
t = p.read_text()

# 1. Add last_login to list
t = t.replace('"is_staff")', '"is_staff", "last_login", "is_active")')

# 2. Disable delete actions + delete button
if "has_delete_permission" not in t:
    t = t.replace(
        "class UserAdmin(BaseUserAdmin):",
        "class UserAdmin(BaseUserAdmin):\n    actions = []\n    def has_delete_permission(self, request, obj=None):\n        return False\n    def has_add_permission(self, request):\n        return request.user.is_superuser"
    )

p.write_text(t)
print("LOCKED - DONE")
print(t)
