import tkinter as tk
from tkinter import messagebox

from db import get_connection
from crypto_utils import hash_text
from vault import delete, search, view_all, add_password
from auth import login_gui


# ---------- LOGIN FUNCTION ----------

def gui_login():

    username = username_entry.get()
    master = password_entry.get()

    ok, msg = login_gui(username, master)

    if not ok:
        messagebox.showerror("Error", msg)
        return

    messagebox.showinfo("Success", msg)

    root.withdraw()
    open_vault(username, master)


def open_signup():

    win = tk.Toplevel()
    win.title("Create Account")
    win.geometry("300x250")

    tk.Label(win, text="New Username").pack(pady=5)
    user_entry = tk.Entry(win)
    user_entry.pack()

    tk.Label(win, text="Master Password").pack(pady=5)
    pass_entry = tk.Entry(win, show="*")
    pass_entry.pack()

    def do_signup():

        username = user_entry.get()
        master = pass_entry.get()

        if username == "" or master == "":
            messagebox.showerror("Error", "Fill all fields")
            return

        # ⭐ manual signup logic (GUI version)
        conn = get_connection()
        cur = conn.cursor()

        cur.execute(
            "SELECT username FROM users WHERE username=?",
            (username,)
        )

        if cur.fetchone():
            messagebox.showerror("Error", "User already exists")
            conn.close()
            return

        cur.execute(
            "INSERT INTO users(username, master_hash) VALUES (?, ?)",
            (username, hash_text(master))
        )

        conn.commit()
        conn.close()

        messagebox.showinfo("Success", "Account Created")
        win.destroy()

    tk.Button(win, text="Create Account", command=do_signup).pack(pady=20)

# ---------- VAULT DASHBOARD ----------

def open_vault(user, master):

    vault = tk.Toplevel()
    vault.title("Vault Dashboard")
    vault.geometry("400x400")

    tk.Label(vault, text=f"Welcome {user}", font=("Arial", 14)).pack(pady=10)

    tk.Button(
        vault,
        text="Add Password",
        width=20,
        command=lambda: add_password(user, master)
    ).pack(pady=5)

    tk.Button(
        vault,
        text="View Passwords",
        width=20,
        command=lambda: view_all(user, master)
    ).pack(pady=5)

    tk.Button(
        vault,
        text="Search Password",
        width=20,
        command=lambda: search(user, master)
    ).pack(pady=5)

    tk.Button(
        vault,
        text="Delete Password",
        width=20,
        command=lambda: delete(user)
    ).pack(pady=5)

    def logout():
        vault.destroy()
        root.deiconify()

    tk.Button(
        vault,
        text="Logout",
        width=20,
        bg="red",
        fg="white",
        command=logout
    ).pack(pady=20)


# ---------- ROOT LOGIN WINDOW ----------

root = tk.Tk()
root.title("Vault Login")
root.geometry("300x250")

tk.Label(root, text="Username").pack(pady=5)
username_entry = tk.Entry(root)
username_entry.pack()

tk.Label(root, text="Password").pack(pady=5)
password_entry = tk.Entry(root, show="*")
password_entry.pack()

tk.Button(root, text="Login", width=15, command=gui_login).pack(pady=10)

tk.Button(root, text="Signup", width=15, command=open_signup).pack()

root.mainloop()