# Bangladesh Bus Ticket Booking System

A console-based **Bus Ticket Booking System** developed using Python and Object-Oriented Programming (OOP). The application allows passengers to view available buses and book tickets, while administrators can securely log in and manage bus information.

This project demonstrates practical implementation of OOP concepts, class interaction, object relationships, and basic input validation in Python.

## Features

### Passenger Features
- View all registered buses.
- Check total, booked, and available seats.
- Book a bus ticket using the bus number.
- View booking confirmation with passenger and bus information.
- Fixed ticket fare of **৳500**.

### Admin Features
- Admin authentication system.
- Add new buses with bus number, route, and total seats.
- Prevent duplicate bus registration.
- View all registered buses.
- Logout from the admin panel.

## Technologies Used

- **Programming Language:** Python
- **Core Concepts:** Object-Oriented Programming (OOP)
- **Application Type:** Console-Based Application

## Project Structure

```text
Bangladesh_Bus_Ticket_Booking_System/
│
├── main.py
├── bus.py
├── passenger.py
├── bus_system.py
├── admin.py
└── README.md
```

## Class Overview

The project is organized into separate classes, each responsible for a specific part of the application.

| Class | Responsibility |
|---|---|
| `Bus` | Stores bus information and manages seat availability and booking. |
| `Passenger` | Stores passenger details and maintains a reference to the booked bus object. |
| `BusSystem` | Manages registered buses, passengers, and ticket bookings. |
| `Admin` | Handles administrator authentication and bus addition. |

## Object-Oriented Programming Concepts

This project applies several fundamental OOP concepts:

**1. Classes and Objects**

The application uses separate classes such as `Bus`, `Passenger`, `BusSystem`, and `Admin` to organize related data and functionality.

**2. Encapsulation**

Attributes and related methods are grouped inside their respective classes.

**3. Object Association**

The `Passenger` class maintains a reference to a `Bus` object, connecting passenger information with the booked bus.

**4. Method Interaction**

Different classes interact with each other to perform operations. For example, the `Admin` class communicates with `BusSystem` to add new buses.

## Application Workflow

1. The application starts with the main user menu.
2. Passengers can view buses or book tickets without logging in.
3. Administrators must authenticate using their credentials.
4. After successful authentication, administrators can access the admin menu.
5. Administrators can add new buses and view registered buses.
6. During ticket booking, the system checks bus availability.
7. If a seat is available, the booking is confirmed and the available seat count is updated.

## Admin Credentials

For demonstration and academic purposes, the application uses predefined administrator credentials.

| Field | Value |
|---|---|
| Username | `admin` |
| Password | `1234` |

**Note:** These credentials are hardcoded for this academic project and should not be used in a production application.

## Installation and Setup

Follow these steps to run the application locally.

### Prerequisites

- Python 3.x installed on your computer.
- A code editor such as Visual Studio Code or PyCharm.

### Step 1: Clone the Repository

```bash
git clone <your-repository-url>
```

### Step 2: Navigate to the Project Directory

```bash
cd Bangladesh_Bus_Ticket_Booking_System
```

### Step 3: Run the Application

```bash
python main.py
```

## Main Menu

When the application starts, users can access the following options:

```text
Welcome to Bangladesh Bus Ticket Booking System!!

1. Admin Login
2. Book Ticket
3. View Buses
4. Exit

Enter Your Choice:
```

### Admin Menu

After successful authentication, administrators can access:

```text
Admin Menu!!!

1. Add Bus
2. View All Buses
3. Logout

Enter Your Choice:
```

## Current Limitations

- Bus and passenger information is stored in memory using Python lists.
- Data is not permanently saved after the application closes.
- The application uses a predefined administrator account.
- There is no graphical user interface or database integration.

## Future Improvements

Possible improvements for future versions include:

- Integrating MySQL or SQLite for permanent data storage.
- Implementing individual passenger booking history.
- Adding ticket cancellation functionality.
- Introducing multiple-seat booking.
- Generating unique ticket IDs.
- Developing a graphical user interface.
- Implementing stronger authentication and user management.

## Learning Outcomes

Through this project, I practiced:

- Designing and implementing Python classes.
- Creating and managing objects.
- Understanding object references and relationships.
- Implementing methods that interact across multiple classes.
- Managing collections of objects using Python lists.
- Handling basic input validation and application workflows.
- Applying OOP principles to solve a practical problem.

## Author

**Farhad Bhuiyan**

Computer Science and Engineering Student

GitHub: [Farhad-Bhuiyan](https://github.com/Farhad-Bhuiyan)

---

*This project was developed as part of the Object-Oriented Programming (OOP) with Python final examination.*
