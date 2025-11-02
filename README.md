# Classroom Booking System

A simple command-line application for managing and booking classrooms. This system allows users to create new rooms, book time slots, and find rooms based on specific criteria.

## Features

- Create new rooms with unique IDs
- Book rooms for specific hours
- Search rooms by:
  - Building name
  - Minimum capacity
  - Availability at a specific hour
- View room details and schedules
- Automatic state saving/loading using CSV

## Files Structure

- `main.py`: The main program with the menu-driven interface
- `booking_system.py`: Core booking system functionality
- `room.py`: Room class definition
- `exceptions.py`: Custom exception classes
- `bookings_final_state.csv`: Auto-generated file storing the system state

## How to Run

1. Make sure you have Python 3.x installed
2. Navigate to the project directory
3. Run the program:
   ```
   python main.py
   ```

## Usage Guide

### 1. Adding a New Room
- Select option 1
- Enter the room number (e.g., "NAB101")
- Enter the building name (e.g., "NAB")
- Enter the room capacity (e.g., 50)

### 2. Booking a Room
- Select option 2
- Enter the room number
- Enter the hour (0-23)

### 3. Viewing Room Details
- Select option 3
- Enter the room number
- View room information and booked hours

### 4. Finding Rooms
- Select option 4
- Enter search criteria (press Enter to skip any):
  - Building name
  - Minimum capacity
  - Hour to check availability

### 5. Exiting
- Select option 5
- System state will be automatically saved to CSV

## Error Handling

The system handles various errors gracefully:
- `RoomNotFoundError`: When accessing a non-existent room
- `TimeslotAlreadyBookedError`: When booking an already occupied time slot
- `RoomAlreadyExistsError`: When creating a room with an existing ID

## Data Persistence

- Room data is automatically saved to `bookings_final_state.csv` when exiting
- Data is automatically loaded when starting the program