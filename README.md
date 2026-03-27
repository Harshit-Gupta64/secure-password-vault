# Password Vault

A lightweight Python password manager with both CLI and Tkinter GUI interfaces.

It supports account signup/login, encrypted password storage, search/update/delete operations, password generation, clipboard copy, basic account lockout, and audit logging.

## Features

- User accounts with SHA-256 hashed master password
- Per-entry password encryption using `cryptography.fernet`
- Vault operations: add, view, search, update, delete
- Password generator for strong random passwords
- Copy selected passwords to clipboard (`pyperclip`)
- Account lockout after repeated failed login attempts
- Session timeout in CLI after inactivity
- Local SQLite storage with simple backup export
- Audit log file for security/event tracing

## Project Structure

- `main.py` - CLI entry point and interactive menu flow
- `gui.py` - Tkinter GUI login/signup and vault dashboard
- `auth.py` - Signup/login logic, failed-attempt tracking, lockout
- `vault.py` - Core vault CRUD, encryption/decryption, backup export
- `crypto_utils.py` - Hashing, Fernet key derivation, password generation
- `db.py` - SQLite connection and schema creation
- `logger.py` - Audit log writer
- `audit_log.txt` - Runtime activity log
- `vault.db` - SQLite database (created/updated at runtime)

## Requirements

- Python 3.8+
- Packages:
  - `cryptography`
  - `pyperclip`

Tkinter is included with standard Python installations on Windows.

## Installation

1. Open a terminal in the `password_vault` folder.
2. Install dependencies:

```bash
pip install cryptography pyperclip
```

## Run

### CLI mode

```bash
python main.py
```

CLI flow:

- Sign up or log in
- After login, manage saved credentials from menu options
- Session auto-logs out after 5 minutes (300 seconds) of inactivity

### GUI mode

```bash
python gui.py
```

GUI flow:

- Login or create account from the root window
- Open vault dashboard to add/view/search/delete passwords

## Data and Logs

- Database file: `vault.db`
- Backup export: `<username>_vault_backup.db`
- Audit log: `audit_log.txt`

The included `.gitignore` is configured to ignore generated databases, logs, cache files, and JSON artifacts.

## Security Notes

- Password entries are encrypted with a key derived from the master password.
- Master passwords are stored as SHA-256 hashes.
- Login lockout triggers for 60 seconds after 3 failed attempts.
- Backup export currently copies the full database file, which includes all users' records.
- This is a local learning project and not a hardened production-grade secret manager.

## Quick Example (CLI)

1. Start `main.py`
2. Create a user with Signup
3. Log in with your master password
4. Add credentials with `Add`
5. View entries and optionally copy a selected password to clipboard
6. Export a backup if needed

## License

No license file is currently included.
