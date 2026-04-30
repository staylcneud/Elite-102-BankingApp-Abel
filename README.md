# Elite-102-BankingApp-Abel
# PyBank (Terminal Banking App)

## Description
This project is a simple banking system that runs in the terminal using Python. It lets users create accounts, deposit and withdraw money, transfer money between accounts, and view transaction history.

The goal of this project was to practice using Python with databases and organizing code into different files.

---

## Features

- Create a new account  
- Deposit money  
- Withdraw money  
- Transfer money between accounts  
- Check account balance  
- View transaction history  

---

## How to Run

1. Open the project folder in your terminal  
2. Run this command:

```bash
python main.py
````

---

## How to Use

When the program starts, you’ll see a menu.

Just type a number and press enter:

* 1 → Create account
* 2 → Deposit
* 3 → Withdraw
* 4 → Check balance
* 5 → View all accounts
* 6 → Transaction history
* 7 → Transfer money
* 0 → Exit

---

## Files

* `main.py` → runs the program
* `database.py` → handles the database
* `account_logic.py` → controls banking actions
* `ui_menu.py` → shows the menu and handles input

---

## Notes

* The database (`bank.db`) is created automatically
* The program will prevent invalid actions like withdrawing too much money
* All data is saved, so it stays even after closing the program

---

## Author

Abel Getachew

```

---

If you want, I can also:
- :contentReference[oaicite:0]{index=0}
- or :contentReference[oaicite:1]{index=1}
```
