from account_logic import create_account, get_account_balance, update_balance, list_accounts, get_history

def display_welcome():
    print("\n==============================")
    print(" Welcome to PyBank System")
    print("==============================")

def show_main_menu():
    print("\n1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Check Balance")
    print("5. List Accounts")
    print("6. Transaction History")
    print("0. Exit")

def get_int(prompt):
    val = input(prompt)
    if not val.isdigit():
        print("Invalid number.")
        return None
    return int(val)

def handle_create():
    name = input("Name: ")
    try:
        amt = float(input("Initial Deposit: "))
        acc_id = create_account(name, amt)
        print(f"Account created. ID: {acc_id}")
    except:
        print("Invalid input.")

def handle_deposit():
    acc_id = get_int("Account ID: ")
    if acc_id:
        try:
            amt = float(input("Amount: "))
            success, msg = update_balance(acc_id, amt, 'deposit')
            print(msg)
        except:
            print("Invalid amount.")

def handle_withdraw():
    acc_id = get_int("Account ID: ")
    if acc_id:
        try:
            amt = float(input("Amount: "))
            success, msg = update_balance(acc_id, -amt, 'withdraw')
            print(msg)
        except:
            print("Invalid amount.")

def handle_balance():
    acc_id = get_int("Account ID: ")
    if acc_id:
        bal = get_account_balance(acc_id)
        print(f"Balance: ${bal:.2f}" if bal else "Not found.")

def handle_list():
    accounts = list_accounts()
    for acc in accounts:
        print(f"ID:{acc[0]} | {acc[1]} | ${acc[2]:.2f}")

def handle_history():
    acc_id = get_int("Account ID: ")
    if acc_id:
        history = get_history(acc_id)
        for h in history:
            print(h)