from database import init_db
from ui_menu import *

def main():
    init_db()
    
    while True:
        display_welcome()
        show_main_menu()
        
        choice = input("Choice: ")
        
        if choice == '1':
            handle_create()
        elif choice == '2':
            handle_deposit()
        elif choice == '3':
            handle_withdraw()
        elif choice == '4':
            handle_balance()
        elif choice == '5':
            handle_list()
        elif choice == '6':
            handle_history()
        elif choice == '0':
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()