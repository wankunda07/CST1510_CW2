import hashlib

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def register_user(connection, username, password):
    if len(password) < 8:
        return False, "Password is too short"

    existing = connection.execute(
        "SELECT username FROM users WHERE username = ?",
        (username,)
    ).fetchone()

    if existing:
        return False, "Username already exists"

    connection.execute(
    "INSERT INTO users (username, password_hash) VALUES (?, ?)",
    (username, hash_password(password))
    )
    connection.commit()

    return True, "User registered successfully"


def login_user(connection, username, password):
    user = get_user(connection, username)

    if user is None:
        return False, "User not found"

    if user[2] == hash_password(password):
        return True, "Login successful"

    return False, "Incorrect password"


def get_user(connection, username):
    return connection.execute(
        "SELECT rowid, username, password_hash FROM users WHERE username = ?",
        (username,)
    ).fetchone()
