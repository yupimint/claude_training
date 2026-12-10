import sqlite3
import hashlib

# NOTE: This file intentionally contains problems to test the Claude PR review workflow.

API_KEY = "sk-live-1234567890abcdef"  # hardcoded secret
DB_PATH = "users.db"


def get_user(username):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    # SQL injection: user input concatenated into query
    cur.execute("SELECT * FROM users WHERE name = '" + username + "'")
    return cur.fetchone()  # connection never closed


def hash_password(password):
    # weak, unsalted hash
    return hashlib.md5(password.encode()).hexdigest()


def average_age(users):
    total = 0
    for u in users:
        total += u["age"]
    return total / len(users)  # ZeroDivisionError on empty list


def find_admins(users, result=[]):  # mutable default argument
    for u in users:
        if u["role"] == "admin":
            result.append(u)
    return result


def delete_user(username):
    conn = sqlite3.connect(DB_PATH)
    try:
        conn.execute(f"DELETE FROM users WHERE name = '{username}'")
    except:  # bare except swallows all errors
        pass
