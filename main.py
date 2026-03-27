import time

from auth import signup, login
from vault import add_password, view_all, search, delete, update, export_vault
from crypto_utils import generate_password
from db import create_tables


create_tables()

# ---------- Main ----------

while True:
    print("\n1.Signup 2.Login 3.Exit")
    ch = input("Choice: ")

    if ch == "1":
        signup()

    elif ch == "2":
        res = login()
        if not res:
            continue

        user, master = res

        # ⭐ session start
        last_activity = time.time()

        while True:

            if time.time() - last_activity > 300:
                print("\nSession timed out due to inactivity.")
                break

            print("\n1.Add 2.View 3.Search 4.Delete 5.Update 6.Generate Password 7.Export Vault 8.Logout")
            c = input("Choice: ")

            if c == "1":
                add_password(user, master)
                last_activity = time.time()

            elif c == "2":
                view_all(user, master)
                last_activity = time.time()

            elif c == "3":
                search(user, master)
                last_activity = time.time()

            elif c == "4":
                delete(user)
                last_activity = time.time()

            elif c == "5":
                update(user, master)
                last_activity = time.time()

            elif c == "6":
                print("Generated:", generate_password())
                last_activity = time.time()

            elif c == "7":
                export_vault(user)
                last_activity = time.time()

            elif c == "8":
                print("Logged out.")
                break

            else:
                print("Invalid choice")

    elif ch == "3":
        print("Goodbye")
        break

    else:
        print("Invalid choice")