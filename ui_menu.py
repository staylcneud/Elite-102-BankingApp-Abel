from account_logic import *

def menu():
    print("\n===== PYBANK MENU =====")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Balance")
    print("5. Transfer")
    print("6. List Accounts")
    print("7. History")
    print("0. Exit")

# ---------------- CREATE ----------------
def create():
    name = input("Name: ")
    pin = input("PIN: ")
    amount = float(input("Initial deposit: "))
    acc_id = create_account(name, pin, amount)
    print("Account created. ID:", acc_id)

# ---------------- DEPOSIT ----------------
def deposit():
    acc = int(input("Account ID: "))
    pin = input("PIN: ")
    amount = float(input("Amount: "))
    success, msg = update_balance(acc, amount, pin, "deposit")
    print(msg)

# ---------------- WITHDRAW ----------------
def withdraw():
    acc = int(input("Account ID: "))
    pin = input("PIN: ")
    amount = float(input("Amount: "))
    success, msg = update_balance(acc, -amount, pin, "withdraw")
    print(msg)

# ---------------- BALANCE ----------------
def balance():
    acc = int(input("Account ID: "))
    result = get_balance(acc)
    print("Balance:", result)

# ---------------- TRANSFER ----------------
def transfer_money():
    sender = int(input("Sender ID: "))
    receiver = int(input("Receiver ID: "))
    pin = input("PIN: ")
    amount = float(input("Amount: "))

    success, msg = transfer(sender, receiver, amount, pin)
    print(msg)

# ---------------- LIST ----------------
def list_all():
    for acc in list_accounts():
        print(acc)

# ---------------- HISTORY ----------------
def history():
    acc = int(input("Account ID: "))
    for h in get_history(acc):
        print(h)