##  Metro Ticket Booking System (Python + MySQL)
## Project Overview

The Metro Ticket Booking System is a console-based application developed using Python and MySQL.
It allows users to register, log in, book metro tickets, and manage their bookings, while providing an admin panel to monitor revenue and manage stations.

# This project demonstrates practical implementation of:

- Database connectivity using mysql.connector

- CRUD operations

- Input validation & authentication

- Role-based access (User & Admin)

- Revenue calculation system

## Technologies Used

- Python 3

- MySQL

- mysql-connector-python

- Date & Time module (datetime)

##  User Features

After registration and login, users can:

- Register with email & password validation

- Secure login authentication

- Book metro tickets

- Automatic fare calculation (based on station distance)

- View booking history

- Cancel booked tickets

##  Ticket Fare Logic

Fare is calculated based on station order difference

Fare = Distance × 10

##  Admin Features

Admin can access the system using an admin password.

Admin panel includes:

- View all bookings

- View total revenue

- View revenue by date

- Add new stations

- Delete stations (if no bookings exist)

- View all stations (ordered properly)