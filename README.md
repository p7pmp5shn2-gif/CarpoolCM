CarpoolCM 🚗

CarpoolCM is an intercity ride-sharing web application that connects drivers who have available seats with passengers looking for affordable rides between cities such as Douala and Yaoundé.

The application helps users share transportation costs, reduce travel expenses, and make better use of available vehicle seats.

📌 Project Information

* Project Name: CarpoolCM
* Sector: Transport / Mobility
* Type: Intercity Ride-Sharing / Carpooling
* Example Route: Douala → Yaoundé
* Backend: Python Flask
* Frontend: HTML, CSS, JavaScript
* Database: SQL

🎯 Project Objectives

CarpoolCM aims to:

* Connect drivers with passengers travelling in the same direction.
* Allow drivers to publish available rides.
* Allow passengers to search for available rides.
* Help users split transportation costs.
* Reduce the number of empty seats in vehicles.
* Provide a simple and organized ride-booking experience.
* Improve access to affordable intercity transportation.

👥 Main Users

Driver

A driver can:

* Create an account.
* Log in.
* Publish a ride.
* Specify departure and destination.
* Set the date and time.
* Set the price per passenger.
* Specify available seats.
* View passengers who booked a ride.
* Manage their rides.

Passenger

A passenger can:

* Create an account.
* Log in.
* Search for rides.
* Choose a departure and destination.
* View available rides.
* See ride information.
* Book an available seat.
* View their bookings.
* Rate a driver after a ride.
* Report an emergency when necessary.

🚘 Main Features

1. User Registration and Login

Users can create an account and securely log in to CarpoolCM.

2. Ride Creation

Drivers can create rides by providing information such as:

* Departure city
* Destination city
* Date
* Departure time
* Price
* Number of available seats

3. Ride Search

Passengers can search for rides based on:

* Departure location
* Destination
* Date

4. Ride Booking

Passengers can select an available ride and reserve a seat.

The number of available seats is updated after a successful booking.

5. Ratings

Passengers can rate drivers after completing a ride.

Ratings help users identify reliable drivers.

6. Emergency System

Passengers or drivers can report an emergency related to a ride.

An emergency record can contain:

* Ride ID
* User ID
* Emergency message
* Status

7. Ride Management

Drivers can view and manage rides they have created.

Passengers can view their booked rides.

🗄️ Database Structure

The project uses an SQL database.

Main tables include:

users
├── id
├── name
├── email
├── phone
├── password
└── role
drivers
├── id
├── user_id
├── vehicle
├── plate_number
└── seats
rides
├── id
├── driver_id
├── departure
├── destination
├── date
├── time
├── price
└── available_seats
bookings
├── id
├── ride_id
├── passenger_id
├── seats
└── status
ratings
├── id
├── ride_id
├── passenger_id
├── driver_id
└── rating
emergencies
├── id
├── ride_id
├── user_id
├── message
└── status

📁 Project Structure

The Flask project can be organized as follows:

CarpoolCM/
│
├── app.py
├── database.sql
├── requirements.txt
│
├── templates/
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── search.html
│   ├── rides.html
│   ├── create_ride.html
│   ├── booking.html
│   └── profile.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   │
│   ├── js/
│   │   └── script.js
│   │
│   └── images/
│
└── README.md

⚙️ Technologies Used

Frontend

* HTML5
* CSS3
* JavaScript

Backend

* Python
* Flask

Database

* SQL

🚀 Installation

1. Clone or download the project

Open your terminal and navigate to the project folder.

2. Create a virtual environment

python -m venv venv

3. Activate the virtual environment

Windows:

venv\Scripts\activate

4. Install Flask

pip install flask

5. Run the application

python app.py

The application should then be available at:

http://127.0.0.1:5000/

🔐 Security

CarpoolCM should protect user information by:

* Hashing passwords.
* Validating user input.
* Protecting login sessions.
* Preventing unauthorized access.
* Validating ride and booking information.

🔄 Basic User Flow

User
  ↓
Register / Login
  ↓
Choose Driver or Passenger
  ↓
--------------------------------
|                              |
Driver                       Passenger
|                              |
Create Ride                  Search Ride
|                              |
Publish Ride                 Select Ride
|                              |
View Bookings                Book Seat
|                              |
Complete Ride                Complete Ride
|                              |
        Rating / Emergency

🌍 Example

A driver travelling from Douala to Yaoundé has 3 empty seats.

The driver creates a ride:

From: Douala
To: Yaoundé
Date: 30/08/2026
Time: 08:00
Price: 5,000 FCFA
Available seats: 3

Passengers searching for a Douala → Yaoundé ride can find the trip and reserve an available seat.

The passengers and driver can then share the transportation cost.

📈 Future Improvements

Future versions of CarpoolCM could include:

* Online payment.
* GPS and live location tracking.
* Google Maps integration.
* Driver verification.
* Identity verification.
* Push notifications.
* SMS notifications.
* In-app messaging.
* Advanced ride matching.
* Trip history.
* Admin dashboard.
* Real-time emergency alerts.

👨‍💻 Development

CarpoolCM is developed as a Flask-based academic/project prototype for demonstrating an intercity ride-sharing system.

📄 License

This project is intended for educational and development purposes.

⸻

CarpoolCM — Share the ride. Split the cost. Travel together. 🚗🇨🇲