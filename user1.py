from database import connect_db
from datetime import datetime

def book_ticket(user_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT station_name, station_order FROM stations ORDER BY station_order")
    rows = cursor.fetchall()

    if len(rows) < 2:
        print("Minimum 2 stations required.")
        conn.close()
        return

    stations = {row[0].lower(): row[1] for row in rows}

    print("\nAvailable Stations:")
    for row in rows:
        print("-", row[0])

    source = input("Enter Source: ").strip().lower()
    destination = input("Enter Destination: ").strip().lower()

    if source not in stations:
        print("Invalid Source Station!")
        conn.close()
        return

    if destination not in stations:
        print("Invalid Destination Station!")
        conn.close()
        return

    if source == destination:
        print("Source and Destination cannot be same!")
        conn.close()
        return

    distance = abs(stations[source] - stations[destination])
    fare = distance * 10
    today_date = datetime.now().date()

    cursor.execute("""
        INSERT INTO bookings 
        (user_id, source_station, destination_station, distance, fare, journey_date)
        VALUES (%s,%s,%s,%s,%s,%s)
    """, (user_id, source.title(), destination.title(), distance, fare, today_date))

    conn.commit()
    conn.close()

    print("\nTicket Booked Successfully!")
    print("Journey Date:", today_date)
    print("Distance:", distance)
    print("Fare: ₹", fare)


def view_my_bookings(user_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT booking_id, source_station, destination_station, fare, journey_date, booking_time
        FROM bookings WHERE user_id=%s
    """, (user_id,))

    rows = cursor.fetchall()

    if rows:
        for row in rows:
            print(row)
    else:
        print("No Bookings Found.")

    conn.close()


def cancel_ticket(user_id):
    booking_id = input("Enter Booking ID: ").strip()

    if not booking_id.isdigit():
        print("Invalid Booking ID!")
        return

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM bookings WHERE booking_id=%s AND user_id=%s",
        (booking_id, user_id)
    )

    if cursor.rowcount > 0:
        conn.commit()
        print("Ticket Cancelled Successfully!")
    else:
        print("Booking Not Found!")

    conn.close()
