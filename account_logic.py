from database import get_connection

def create_account(name, initial_deposit):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO accounts (name, balance) VALUES (?, ?)",
            (name, initial_deposit)
        )
        conn.commit()
        return cursor.lastrowid

def get_account_balance(account_id):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT balance FROM accounts WHERE id = ?", (account_id,))
        result = cursor.fetchone()
        return result[0] if result else None

def update_balance(account_id, amount_change, trans_type):
    with get_connection() as conn:
        cursor = conn.cursor()
        
        cursor.execute("SELECT balance FROM accounts WHERE id = ?", (account_id,))
        row = cursor.fetchone()
        if not row:
            return False, "Account not found."
        
        current_balance = row[0]
        
        if trans_type == 'withdraw' and current_balance < abs(amount_change):
            return False, "Insufficient funds."
        
        new_balance = current_balance + amount_change
        
        cursor.execute(
            "UPDATE accounts SET balance = ? WHERE id = ?",
            (new_balance, account_id)
        )
        
        cursor.execute(
            "INSERT INTO transactions (account_id, amount, type) VALUES (?, ?, ?)",
            (account_id, amount_change, trans_type)
        )
        
        conn.commit()
        return True, f"New Balance: ${new_balance:.2f}"

def list_accounts():
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, balance FROM accounts")
        return cursor.fetchall()

def get_history(account_id):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT amount, type, timestamp FROM transactions WHERE account_id = ?",
            (account_id,)
        )
        return cursor.fetchall()
    

def transfer(sender_id, receiver_id, amount):
    """Transfers money between two accounts."""
    if amount <= 0:
        return False, "Amount must be greater than 0."

    with get_connection() as conn:
        cursor = conn.cursor()

        # Check sender
        cursor.execute("SELECT balance FROM accounts WHERE id = ?", (sender_id,))
        sender = cursor.fetchone()
        if not sender:
            return False, "Sender account not found."

        # Check receiver
        cursor.execute("SELECT balance FROM accounts WHERE id = ?", (receiver_id,))
        receiver = cursor.fetchone()
        if not receiver:
            return False, "Receiver account not found."

        # Check funds
        if sender[0] < amount:
            return False, "Insufficient funds."

        # Withdraw from sender
        new_sender_balance = sender[0] - amount
        cursor.execute(
            "UPDATE accounts SET balance = ? WHERE id = ?",
            (new_sender_balance, sender_id)
        )

        # Deposit to receiver
        new_receiver_balance = receiver[0] + amount
        cursor.execute(
            "UPDATE accounts SET balance = ? WHERE id = ?",
            (new_receiver_balance, receiver_id)
        )

        # Log transactions
        cursor.execute(
            "INSERT INTO transactions (account_id, amount, type) VALUES (?, ?, ?)",
            (sender_id, -amount, 'withdraw')
        )

        cursor.execute(
            "INSERT INTO transactions (account_id, amount, type) VALUES (?, ?, ?)",
            (receiver_id, amount, 'deposit')
        )

        conn.commit()

        return True, f"Transfer successful! New balance: ${new_sender_balance:.2f}"