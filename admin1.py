from database import connect_db

def admin_panel():
    if input("Enter Admin Password: ") != "Harsha$123":
        print("Wrong Password!")
        return

    while True:
        print("\n--- ADMIN MENU ---")
        print("1. View All Bookings")
        print("2. Total Revenue")
        print("3. Daily Revenue")
        print("4. Add Station")
        print("5. Delete Station")
        print("6. View Stations")
        print("7. Back")

        choice = input("Choose: ")

        conn = connect_db()
        cursor = conn.cursor()

        if choice == "1":
            cursor.execute("""
                SELECT users.name, source_station, destination_station, fare, journey_date
                FROM bookings
                JOIN users ON bookings.user_id = users.user_id
            """)
            for row in cursor.fetchall():
                print(row)

        elif choice == "2":
            cursor.execute("SELECT SUM(fare) FROM bookings")
            revenue = cursor.fetchone()[0]
            print("Total Revenue: ₹", revenue if revenue else 0)

        elif choice == "3":
            date = input("Enter Date (YYYY-MM-DD): ")
            cursor.execute("SELECT SUM(fare) FROM bookings WHERE journey_date=%s", (date,))
            revenue = cursor.fetchone()[0]
            print("Revenue: ₹", revenue if revenue else 0)

        elif choice == "4":
            name = input("Enter Station Name: ")
            order = input("Enter Station Order: ")

            if not order.isdigit():
                print("Order must be numeric!")
            else:
                cursor.execute("SELECT * FROM stations WHERE station_order=%s", (order,))
                if cursor.fetchone():
                    print("Station Order already exists!")
                else:
                    cursor.execute(
                        "INSERT INTO stations (station_name, station_order) VALUES (%s,%s)",
                        (name.title(), int(order))
                    )
                    conn.commit()
                    print("Station Added Successfully!")

        elif choice == "5":
            name = input("Enter Station Name to Delete: ")

            cursor.execute("""
                SELECT * FROM bookings
                WHERE LOWER(source_station)=LOWER(%s)
                OR LOWER(destination_station)=LOWER(%s)
            """, (name, name))

            if cursor.fetchone():
                print("Cannot delete! Station has bookings.")
            else:
                cursor.execute("DELETE FROM stations WHERE LOWER(station_name)=LOWER(%s)", (name,))
                if cursor.rowcount > 0:
                    conn.commit()
                    print("Station Deleted Successfully!")
                else:
                    print("Station Not Found!")

            
        elif choice == "6":
            cursor.execute("SELECT station_id, station_name, station_order FROM stations ORDER BY station_order")
            rows = cursor.fetchall()

            if rows:
                print("\n--- STATIONS LIST ---")
                for row in rows:
                    print(f"ID:{row[0]} | Name:{row[1]} | Order:{row[2]}")
            else:
                print("No stations found.")

        elif choice == "7":
            conn.close()
            break

        conn.close()
