from flask import Flask, request
import sqlite3

app = Flask(__name__)
DATABASE = "bank.db"

# ---------------- STYLE ----------------
style = """
<style>
body {
    font-family: Arial;
    background: #0f172a;
    color: white;
    text-align: center;
}

.container {
    margin-top: 40px;
}

.card {
    background: #1e293b;
    padding: 20px;
    width: 320px;
    margin: auto;
    border-radius: 12px;
    box-shadow: 0 0 10px black;
}

input {
    width: 90%;
    padding: 10px;
    margin: 5px;
    border-radius: 6px;
    border: none;
}

button {
    padding: 10px;
    width: 95%;
    background: #38bdf8;
    border: none;
    border-radius: 6px;
    cursor: pointer;
}

a {
    color: #38bdf8;
    text-decoration: none;
}

.nav a {
    margin: 8px;
    display: inline-block;
}
</style>
"""

# ---------------- DATABASE ----------------
def init_db():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS accounts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            pin TEXT,
            balance REAL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            account_id INTEGER,
            action TEXT,
            amount REAL
        )
    """)

    conn.commit()
    conn.close()

init_db()

def get_account(acc_id):
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, pin, balance FROM accounts WHERE id = ?", (acc_id,))
    acc = cursor.fetchone()
    conn.close()
    return acc

def log_transaction(account_id, action, amount):
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO transactions (account_id, action, amount) VALUES (?, ?, ?)",
        (account_id, action, amount)
    )
    conn.commit()
    conn.close()

# ---------------- HOME ----------------
@app.route("/")
def home():
    return style + """
    <div class='container'>
        <h1>💳 PyBank</h1>

        <div class='nav'>
            <a href='/create'>Create</a>
            <a href='/deposit'>Deposit</a>
            <a href='/withdraw'>Withdraw</a>
            <a href='/transfer'>Transfer</a>
            <a href='/balance'>Balance</a>
            <a href='/transactions'>Transactions</a>
        </div>
    </div>
    """

# ---------------- CREATE ----------------
@app.route("/create", methods=["GET", "POST"])
def create():
    if request.method == "POST":
        name = request.form["name"]
        pin = request.form["pin"]
        balance = float(request.form["balance"])

        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO accounts (name, pin, balance) VALUES (?, ?, ?)",
            (name, pin, balance)
        )
        conn.commit()
        conn.close()

        return style + "<div class='card'>Account Created<br><a href='/'>Back</a></div>"

    return style + """
    <div class='container'>
        <div class='card'>
            <h2>Create Account</h2>
            <form method='post'>
                <input name='name' placeholder='Name'><br>
                <input name='pin' placeholder='PIN'><br>
                <input name='balance' placeholder='Initial Deposit'><br>
                <button>Create</button>
            </form>
            <a href='/'>Back</a>
        </div>
    </div>
    """

# ---------------- DEPOSIT ----------------
@app.route("/deposit", methods=["GET", "POST"])
def deposit():
    if request.method == "POST":
        acc_id = int(request.form["id"])
        pin = request.form["pin"]
        amount = float(request.form["amount"])

        acc = get_account(acc_id)

        if not acc or acc[2] != pin:
            return style + "<div class='card'>Wrong ID or PIN<br><a href='/'>Back</a></div>"

        new_balance = acc[3] + amount

        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()
        cursor.execute("UPDATE accounts SET balance = ? WHERE id = ?", (new_balance, acc_id))
        conn.commit()
        conn.close()

        log_transaction(acc_id, "deposit", amount)

        return style + f"<div class='card'>Deposited<br>Balance: {new_balance}<br><a href='/'>Back</a></div>"

    return style + """
    <div class='container'>
        <div class='card'>
            <h2>Deposit</h2>
            <form method='post'>
                <input name='id' placeholder='Account ID'><br>
                <input name='pin' placeholder='PIN'><br>
                <input name='amount' placeholder='Amount'><br>
                <button>Deposit</button>
            </form>
            <a href='/'>Back</a>
        </div>
    </div>
    """

# ---------------- WITHDRAW ----------------
@app.route("/withdraw", methods=["GET", "POST"])
def withdraw():
    if request.method == "POST":
        acc_id = int(request.form["id"])
        pin = request.form["pin"]
        amount = float(request.form["amount"])

        acc = get_account(acc_id)

        if not acc or acc[2] != pin:
            return style + "<div class='card'>Wrong ID or PIN<br><a href='/'>Back</a></div>"

        if acc[3] < amount:
            return style + "<div class='card'>Not enough money<br><a href='/'>Back</a></div>"

        new_balance = acc[3] - amount

        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()
        cursor.execute("UPDATE accounts SET balance = ? WHERE id = ?", (new_balance, acc_id))
        conn.commit()
        conn.close()

        log_transaction(acc_id, "withdraw", amount)

        return style + f"<div class='card'>Withdraw success<br>Balance: {new_balance}<br><a href='/'>Back</a></div>"

    return style + """
    <div class='container'>
        <div class='card'>
            <h2>Withdraw</h2>
            <form method='post'>
                <input name='id' placeholder='Account ID'><br>
                <input name='pin' placeholder='PIN'><br>
                <input name='amount' placeholder='Amount'><br>
                <button>Withdraw</button>
            </form>
            <a href='/'>Back</a>
        </div>
    </div>
    """

# ---------------- TRANSFER ----------------
@app.route("/transfer", methods=["GET", "POST"])
def transfer():
    if request.method == "POST":
        sender = int(request.form["sender"])
        receiver = int(request.form["receiver"])
        pin = request.form["pin"]
        amount = float(request.form["amount"])

        s = get_account(sender)
        r = get_account(receiver)

        if not s or not r:
            return style + "<div class='card'>Invalid accounts<br><a href='/'>Back</a></div>"

        if s[2] != pin:
            return style + "<div class='card'>Wrong PIN<br><a href='/'>Back</a></div>"

        if s[3] < amount:
            return style + "<div class='card'>Not enough money<br><a href='/'>Back</a></div>"

        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()

        cursor.execute("UPDATE accounts SET balance = ? WHERE id = ?", (s[3] - amount, sender))
        cursor.execute("UPDATE accounts SET balance = ? WHERE id = ?", (r[3] + amount, receiver))

        conn.commit()
        conn.close()

        log_transaction(sender, "transfer-out", amount)
        log_transaction(receiver, "transfer-in", amount)

        return style + "<div class='card'>Transfer complete<br><a href='/'>Back</a></div>"

    return style + """
    <div class='container'>
        <div class='card'>
            <h2>Transfer</h2>
            <form method='post'>
                <input name='sender' placeholder='Sender ID'><br>
                <input name='receiver' placeholder='Receiver ID'><br>
                <input name='pin' placeholder='PIN'><br>
                <input name='amount' placeholder='Amount'><br>
                <button>Transfer</button>
            </form>
            <a href='/'>Back</a>
        </div>
    </div>
    """

# ---------------- BALANCE ----------------
@app.route("/balance", methods=["GET", "POST"])
def balance():
    if request.method == "POST":
        acc_id = int(request.form["id"])
        pin = request.form["pin"]

        acc = get_account(acc_id)

        if not acc or acc[2] != pin:
            return style + "<div class='card'>Wrong ID or PIN<br><a href='/'>Back</a></div>"

        return style + f"<div class='card'>Balance: {acc[3]}<br><a href='/'>Back</a></div>"

    return style + """
    <div class='container'>
        <div class='card'>
            <h2>Balance</h2>
            <form method='post'>
                <input name='id' placeholder='Account ID'><br>
                <input name='pin' placeholder='PIN'><br>
                <button>Check</button>
            </form>
            <a href='/'>Back</a>
        </div>
    </div>
    """

# ---------------- TRANSACTIONS ----------------
@app.route("/transactions", methods=["GET", "POST"])
def transactions():
    if request.method == "POST":
        acc_id = int(request.form["id"])
        pin = request.form["pin"]

        acc = get_account(acc_id)

        if not acc or acc[2] != pin:
            return style + "<div class='card'>Wrong ID or PIN<br><a href='/'>Back</a></div>"

        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()
        cursor.execute("SELECT action, amount FROM transactions WHERE account_id = ?", (acc_id,))
        rows = cursor.fetchall()
        conn.close()

        output = "<h2>Transactions</h2>"

        if not rows:
            output += "<p>No transactions yet</p>"
        else:
            for r in rows:
                output += f"<p>{r[0]} : ${r[1]}</p>"

        return style + f"<div class='card'>{output}<br><a href='/'>Back</a></div>"

    return style + """
    <div class='container'>
        <div class='card'>
            <h2>Transactions</h2>
            <form method='post'>
                <input name='id' placeholder='Account ID'><br>
                <input name='pin' placeholder='PIN'><br>
                <button>View</button>
            </form>
            <a href='/'>Back</a>
        </div>
    </div>
    """

# ---------------- RUN ----------------
if __name__ == "__main__":
    app.run(debug=True)