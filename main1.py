from auth import register, login
from user1 import book_ticket, view_my_bookings, cancel_ticket
from admin1 import admin_panel

while True:
    print("\n===== METRO TICKET SYSTEM =====")
    print("1. Register")
    print("2. Login")
    print("3. Admin")
    print("4. Exit")

    choice = input("Select Option: ")

    if choice == "1":
        register()

    elif choice == "2":
        user_id = login()
        if user_id:
            while True:
                print("\n--- USER MENU ---")
                print("1. Book Ticket")
                print("2. View My Bookings")
                print("3. Cancel Ticket")
                print("4. Logout")

                u_choice = input("Choose: ")

                if u_choice == "1":
                    book_ticket(user_id)
                elif u_choice == "2":
                    view_my_bookings(user_id)
                elif u_choice == "3":
                    cancel_ticket(user_id)
                elif u_choice == "4":
                    break

    elif choice == "3":
        admin_panel()

    elif choice == "4":
        print("Thank You!")
        break
