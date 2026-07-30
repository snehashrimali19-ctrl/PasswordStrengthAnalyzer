# Password Strength Analyzer
# Internship Project

import random
import string
import sqlite3

# -------------------------------
# Database Create
# -------------------------------

conn = sqlite3.connect("passwords.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS passwords(
    password TEXT
)
""")

conn.commit()

# -------------------------------
# Common Password List
# -------------------------------

common_passwords = [
    "123456",
    "password",
    "admin",
    "qwerty",
    "abc123"
]

# -------------------------------
# Take Password Input
# -------------------------------

password = input("Enter Your Password: ")

score = 0

print("\n------ Password Analysis ------")

# -------------------------------
# 1. Length Check
# -------------------------------

if len(password) >= 8:
    print("✔ Good Password Length")
    score += 1
else:
    print("✘ Password should be at least 8 characters")

# -------------------------------
# 2. Uppercase Check
# -------------------------------

has_upper = False

for ch in password:
    if ch.isupper():
        has_upper = True

if has_upper:
    print("✔ Uppercase Letter Present")
    score += 1
else:
    print("✘ Uppercase Letter Missing")

# -------------------------------
# 3. Lowercase Check
# -------------------------------

has_lower = False

for ch in password:
    if ch.islower():
        has_lower = True

if has_lower:
    print("✔ Lowercase Letter Present")
    score += 1
else:
    print("✘ Lowercase Letter Missing")

# -------------------------------
# 4. Number Check
# -------------------------------

has_digit = False

for ch in password:
    if ch.isdigit():
        has_digit = True

if has_digit:
    print("✔ Number Present")
    score += 1
else:
    print("✘ Number Missing")

# -------------------------------
# 5. Special Character Check
# -------------------------------

special = "!@#$%^&*()"

has_special = False

for ch in password:
    if ch in special:
        has_special = True

if has_special:
    print("✔ Special Character Present")
    score += 1
else:
    print("✘ Special Character Missing")

# -------------------------------
# 6. Uniqueness Check
# -------------------------------

if password.lower() in common_passwords:
    print("✘ This is a Common Password")
else:
    print("✔ Password is Unique")
    score += 1

# -------------------------------
# Optional Database Check
# -------------------------------

cursor.execute("SELECT * FROM passwords WHERE password=?", (password,))
old = cursor.fetchone()

if old:
    print("⚠ You have already used this password.")
else:
    cursor.execute("INSERT INTO passwords(password) VALUES(?)", (password,))
    conn.commit()

# -------------------------------
# Password Strength
# -------------------------------

print("\nScore :", score, "/6")

if score <= 2:
    print("Password Strength : Weak")

elif score <= 4:
    print("Password Strength : Moderate")

else:
    print("Password Strength : Strong")

# -------------------------------
# Suggestions
# -------------------------------

print("\nSuggestions")

if len(password) < 8:
    print("- Increase Password Length")

if not has_upper:
    print("- Add Uppercase Letter")

if not has_lower:
    print("- Add Lowercase Letter")

if not has_digit:
    print("- Add Numbers")

if not has_special:
    print("- Add Special Character")

if password.lower() in common_passwords:
    print("- Avoid Common Passwords")

# -------------------------------
# Generate Strong Password
# -------------------------------

print("\nSuggested Strong Password:")

characters = string.ascii_letters + string.digits + "!@#$%^&*()"

strong_password = ""

for i in range(12):
    strong_password += random.choice(characters)

print(strong_password)

conn.close()