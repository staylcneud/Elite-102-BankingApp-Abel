from database import get_connection

# ---------------- CREATE ACCOUNT ----------------
def create_account(name, pin, initial_deposit):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO accounts (name, pin, balance) VALUES (?, ?, ?)",
            (name, pin, initial_deposit)
        )
        conn.commit()
        return cursor.lastrowid

# ---------------- GET ACCOUNT ----------------
def get_account(account_id):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, name, pin, balance FROM accounts WHERE id = ?",
            (account_id,)
        )
        return cursor.fetchone()

# ---------------- BALANCE ----------------
def get_balance(account_id):
    acc = get_account(account_id)
    return acc[3] if acc else None

# ---------------- DEPOSIT / WITHDRAW ----------------
def update_balance(account_id, amount, pin, action):
    with get_connection() as conn:
        cursor = conn.cursor()

        cursor.execute("SELECT balance, pin FROM accounts WHERE id = ?", (account_id,))
        row = cursor.fetchone()

        if not row:
            return False, "Account not found."

        balance, stored_pin = row

        if pin != stored_pin:
            return False, "Incorrect PIN."

        if action == "withdraw" and balance < amount:
            return False, "Not enough money."

        new_balance = balance + amount

        cursor.execute(
            "UPDATE accounts SET balance = ? WHERE id = ?",
            (new_balance, account_id)
        )

        cursor.execute(
            "INSERT INTO transactions (account_id, amount, type) VALUES (?, ?, ?)",
            (account_id, amount, action)
        )

        conn.commit()
        return True, f"New balance: ${new_balance:.2f}"

# ---------------- TRANSFER ----------------
def transfer(sender_id, receiver_id, amount, pin):
    with get_connection() as conn:
        cursor = conn.cursor()

        cursor.execute("SELECT balance, pin FROM accounts WHERE id = ?", (sender_id,))
        sender = cursor.fetchone()

        cursor.execute("SELECT balance FROM accounts WHERE id = ?", (receiver_id,))
        receiver = cursor.fetchone()

        if not sender or not receiver:
            return False, "Invalid account."

        if sender[1] != pin:
            return False, "Wrong PIN."

        if sender[0] < amount:
            return False, "Not enough money."

        # update sender
        cursor.execute(
            "UPDATE accounts SET balance = ? WHERE id = ?",
            (sender[0] - amount, sender_id)
        )

        # update receiver
        cursor.execute(
            "UPDATE accounts SET balance = ? WHERE id = ?",
            (receiver[0] + amount, receiver_id)
        )

        conn.commit()
        return True, "Transfer successful."

# ---------------- LIST ACCOUNTS ----------------
def list_accounts():
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, balance FROM accounts")
        return cursor.fetchall()

# ---------------- HISTORY ----------------
def get_history(account_id):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT amount, type FROM transactions WHERE account_id = ?",
            (account_id,)
        )
        return cursor.fetchall()