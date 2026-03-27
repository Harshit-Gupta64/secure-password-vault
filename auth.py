import getpass
import time

from logger import log_event
from db import get_connection
from crypto_utils import hash_text


LOGIN_ATTEMPTS = {}
LOCKED_USERS = {}


# ---------- SIGNUP (CLI) ----------

def signup():
    conn = get_connection()
    cur = conn.cursor()

    username = input("Create Username: ")

    cur.execute(
        "SELECT username FROM users WHERE username=?",
        (username,)
    )

    if cur.fetchone():
        print("User already exists")
        log_event(username, "SIGNUP_FAIL_USER_EXISTS")
        conn.close()
        return None

    master = getpass.getpass("Create Master Password: ")

    cur.execute(
        "INSERT INTO users(username, master_hash) VALUES (?, ?)",
        (username, hash_text(master))
    )

    conn.commit()
    conn.close()

    print("User Created")
    log_event(username, "SIGNUP_SUCCESS")


# ---------- LOGIN (CLI) ----------

def login():

    conn = get_connection()
    cur = conn.cursor()

    username = input("Username: ")

    # lock check
    if username in LOCKED_USERS:
        remaining = LOCKED_USERS[username] - time.time()
        if remaining > 0:
            print(f"Account locked. Try again in {int(remaining)} seconds.")
            log_event(username, f"LOGIN_BLOCKED {int(remaining)}s")
            conn.close()
            return None
        else:
            del LOCKED_USERS[username]
            LOGIN_ATTEMPTS[username] = 0

    cur.execute(
        "SELECT master_hash FROM users WHERE username=?",
        (username,)
    )

    row = cur.fetchone()

    if not row:
        print("User not found")
        log_event(username, "LOGIN_FAIL_NO_USER")
        conn.close()
        return None

    master = getpass.getpass("Master Password: ")

    if hash_text(master) != row[0]:

        LOGIN_ATTEMPTS[username] = LOGIN_ATTEMPTS.get(username, 0) + 1

        print("Wrong Password")
        log_event(username, f"LOGIN_FAIL_WRONG_PASS attempt={LOGIN_ATTEMPTS[username]}")

        if LOGIN_ATTEMPTS[username] >= 3:
            print("Too many failed attempts. Account locked for 60 seconds.")
            LOCKED_USERS[username] = time.time() + 60
            LOGIN_ATTEMPTS[username] = 0
            log_event(username, "ACCOUNT_LOCKED_60s")

        conn.close()
        return None

    # success
    LOGIN_ATTEMPTS[username] = 0

    print("Login Success")
    log_event(username, "LOGIN_SUCCESS")

    conn.close()
    return username, master


# ---------- LOGIN (GUI VERSION) ----------

def login_gui(username, master):

    conn = get_connection()
    cur = conn.cursor()

    # lock check
    if username in LOCKED_USERS:
        remaining = LOCKED_USERS[username] - time.time()
        if remaining > 0:
            log_event(username, f"LOGIN_BLOCKED {int(remaining)}s")
            conn.close()
            return False, f"Account locked. Try in {int(remaining)} sec"
        else:
            del LOCKED_USERS[username]
            LOGIN_ATTEMPTS[username] = 0

    cur.execute(
        "SELECT master_hash FROM users WHERE username=?",
        (username,)
    )

    row = cur.fetchone()

    if not row:
        log_event(username, "LOGIN_FAIL_NO_USER")
        conn.close()
        return False, "User not found"

    if hash_text(master) != row[0]:

        LOGIN_ATTEMPTS[username] = LOGIN_ATTEMPTS.get(username, 0) + 1

        log_event(username, f"LOGIN_FAIL_WRONG_PASS attempt={LOGIN_ATTEMPTS[username]}")

        if LOGIN_ATTEMPTS[username] >= 3:
            LOCKED_USERS[username] = time.time() + 60
            LOGIN_ATTEMPTS[username] = 0
            log_event(username, "ACCOUNT_LOCKED_60s")
            conn.close()
            return False, "Too many attempts. Locked 60 sec"

        conn.close()
        return False, "Wrong password"

    # success
    LOGIN_ATTEMPTS[username] = 0

    log_event(username, "LOGIN_SUCCESS")

    conn.close()
    return True, "Login Success"