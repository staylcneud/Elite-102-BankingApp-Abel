from database import init_db
from ui_menu import *

def main():
    init_db()

    while True:
        menu()
        choice = input("Choose: ")

        if choice == "1":
            create()
        elif choice == "2":
            deposit()
        elif choice == "3":
            withdraw()
        elif choice == "4":
            balance()
        elif choice == "5":
            transfer_money()
        elif choice == "6":
            list_all()
        elif choice == "7":
            history()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

main()