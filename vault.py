import getpass
import pyperclip
import shutil

from logger import log_event
from db import get_connection
from crypto_utils import generate_key, generate_password, validate_password

# ---------- Vault Ops ----------

def add_password(user, master):
    conn = get_connection()
    cur = conn.cursor()

    site = input("Site: ")

    cur.execute(
        "SELECT id FROM passwords WHERE username=? AND site=?",
        (user, site)
    )

    if cur.fetchone():
        print("Already exists")
        log_event(user, f"PASSWORD_ADDED {site}")
        conn.close()
        return

    uname = input("Account Username: ")
    pwd = getpass.getpass("Password (leave empty to auto-generate): ")

    if pwd == "":
        pwd = generate_password()
        print("Generated Password:", pwd)

    f = generate_key(master)
    enc = f.encrypt(pwd.encode()).decode()

    cur.execute(
        "INSERT INTO passwords(username,site,site_username,password) VALUES(?,?,?,?)",
        (user, site, uname, enc)
    )

    conn.commit()
    conn.close()

    print("Saved")
    log_event(user, f"PASSWORD_ADDED {site}")

def view_all(user, master):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "SELECT site, site_username, password FROM passwords WHERE username=?",
        (user,)
    )

    rows = cur.fetchall()

    if not rows:
        print("Vault Empty")
        log_event(user, "VAULT_VIEWED")
        conn.close()
        return

    f = generate_key(master)

    print("\nSaved Accounts:")

    for i, (site, uname, enc) in enumerate(rows, start=1):
        print(f"{i}. {site} -> {uname}")

    choice = input("Select number to copy password (or press Enter to exit): ")

    if choice == "":
        conn.close()
        return

    idx = int(choice) - 1

    site, uname, enc = rows[idx]
    dec = f.decrypt(enc.encode()).decode()

    pyperclip.copy(dec)

    print("Password copied to clipboard")
    log_event(user, f"PASSWORD_COPIED {site}")

    conn.close()

def search(user, master):
    conn = get_connection()
    cur = conn.cursor()

    site = input("Site: ")

    cur.execute(
        "SELECT site_username, password FROM passwords WHERE username=? AND site=?",
        (user, site)
    )

    row = cur.fetchone()

    if not row:
        print("Not Found")
        log_event(user, f"PASSWORD_SEARCH {site}")
        conn.close()
        return

    f = generate_key(master)
    dec = f.decrypt(row[1].encode()).decode()

    print("Username:", row[0])
    print("Password:", dec)

    log_event(user, f"PASSWORD_VIEWED {site}")

    conn.close()


def delete(user):
    conn = get_connection()
    cur = conn.cursor()

    site = input("Site: ")

    cur.execute(
        "DELETE FROM passwords WHERE username=? AND site=?",
        (user, site)
    )

    conn.commit()

    if cur.rowcount:
        print("Deleted")
        log_event(user, f"PASSWORD_DELETED {site}")
    else:
        print("Not Found")
        log_event(user, f"PASSWORD_DELETE_FAILED {site}")

    conn.close()


def update(user, master):
    conn = get_connection()
    cur = conn.cursor()

    site = input("Site: ")

    cur.execute(
        "SELECT id FROM passwords WHERE username=? AND site=?",
        (user, site)
    )

    if not cur.fetchone():
        print("Not Found")
        log_event(user, f"PASSWORD_UPDATE_FAILED {site}")
        conn.close()
        return

    new_pwd = getpass.getpass("New Password: ")

    f = generate_key(master)
    enc = f.encrypt(new_pwd.encode()).decode()

    cur.execute(
        "UPDATE passwords SET password=? WHERE username=? AND site=?",
        (enc, user, site)
    )

    conn.commit()
    conn.close()

    print("Updated")
    log_event(user, f"PASSWORD_UPDATED {site}")


def export_vault(user):
    backup_name = f"{user}_vault_backup.db"
    shutil.copy("vault.db", backup_name)

    print("Vault backup created:", backup_name)

    log_event(user, f"VAULT_EXPORTED")




    