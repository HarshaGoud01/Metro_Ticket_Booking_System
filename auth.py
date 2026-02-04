from database import connect_db

def register():
    conn = connect_db()
    cursor = conn.cursor()

    # Input from user
    name = input("Enter Name: ").strip()
    email = input("Enter Email: ").strip()
    password = input("Enter Password: ").strip()

    # ---------------- Validation ----------------

    # Check empty fields
    if not name or not email or not password:
        print("All fields are required!")
        cursor.close()
        conn.close()
        return

    # Email validation (must contain '@', not start/end with '@')
    if "@" not in email or email.startswith("@") or email.endswith("@"):
        print("Invalid email format!")
        cursor.close()
        conn.close()
        return

    # Check duplicate email
    cursor.execute("SELECT email FROM users WHERE email = %s", (email,))
    if cursor.fetchone():
        print("Email already exists!")
        cursor.close()
        conn.close()
        return

    # Password validation
    if len(password) < 8:
        print("Password must be at least 8 characters long!")
        cursor.close()
        conn.close()
        return

    # Password must contain at least one special character
    special_characters = "!@#$%^&*()_+-=[]{}|;:,.<>?/"
    if not any(char in special_characters for char in password):
        print("Password must contain at least one special character!")
        cursor.close()
        conn.close()
        return

    # Password can only contain letters, numbers, and special characters (no spaces)
    if " " in password:
        print("Password cannot contain spaces!")
        cursor.close()
        conn.close()
        return

    # ---------------- Insert User ----------------
    cursor.execute(
        "INSERT INTO users (name, email, password) VALUES (%s, %s, %s)",
        (name, email, password)
    )
    conn.commit()

    print("Registration Successful!")

    cursor.close()
    conn.close()



def login():
    conn = connect_db()
    cursor = conn.cursor()

    email = input("Enter Email: ")
    password = input("Enter Password: ")

    cursor.execute(
        "SELECT user_id FROM users WHERE email=%s AND password=%s",
        (email, password)
    )

    user = cursor.fetchone()
    conn.close()

    if user:
        print("Login Successful!")
        return user[0]
    else:
        print("Invalid Credentials!")
        return None
