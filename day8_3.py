def admin_only(func):
    def wrapper(username):
        if username == "admin":
            return func(username)
        else:
            print("Access Denied")
    return wrapper


@admin_only
def dashboard(username):
    print(f"Welcome {username}! You are viewing the admin dashboard.")


print("Login as admin:")
dashboard("admin")   

print("\nLogin as normal user:")
dashboard("rahul")   
