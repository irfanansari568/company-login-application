def login(username, password):
if not username or not username.strip():
return "Username cannot be empty"

if username == "admin" and password == "admin123":
return f"Welcome, {username}!"

return "Invalid username or password"


if __name__ == "__main__":
print(login("admin", "admin123"))
