from booking_system import BookingSystem
from exceptions import RoomNotFoundError, TimeslotAlreadyBookedError, RoomAlreadyExistsError

def get_hour():
    while True:
        try:
            hour = int(input("Enter hour (0-23): "))
            if 0 <= hour <= 23:
                return hour
            print("Hour must be between 0-23")
        except ValueError:
            print("Invalid input")

def main():
    system = BookingSystem()
    menu = """
Classroom Booking System
1. Book a room
2. View room details
3. Find rooms
4. List all rooms
5. Add new room
6. Exit"""

    while True:
        try:
            print(menu)
            choice = input("Enter choice (1-6): ")

            if choice == "1":
                room_no = input("Enter room number: ")
                system.book_room(room_no, get_hour())
                print(f"Room {room_no} booked successfully!")

            elif choice == "2":
                room = system.get_room(input("Enter room number: "))
                print(f"\nRoom {room.room_no} ({room.building})")
                print(f"Capacity: {room.capacity}")
                print(f"Booked Hours: {sorted(room.booked_hours) or 'None'}")

            elif choice == "3":
                building = input("Building name (Enter to skip): ") or None
                min_cap = input("Minimum capacity (Enter to skip): ")
                hour = input("Check availability for hour (Enter to skip): ")
                
                rooms = system.find_rooms(
                    building,
                    int(min_cap) if min_cap else None,
                    int(hour) if hour else None
                )
                print("\nMatching Rooms:")
                for room in rooms:
                    print(str(room))

            elif choice == "4":
                print("\nAll Rooms:")
                for room in system.rooms.values():
                    print(str(room))

            elif choice == "5":
                room_no = input("Enter room number: ")
                building = input("Enter building name: ")
                capacity = int(input("Enter room capacity: "))
                system.add_room(room_no, building, capacity)
                print(f"Room {room_no} added successfully!")

            elif choice == "6":
                system.save_to_csv()
                print("Changes saved. Goodbye!")
                break

            else:
                print("Invalid choice")

        except (RoomNotFoundError, TimeslotAlreadyBookedError, 
                RoomAlreadyExistsError) as e:
            print(f"Error: {e}")
        except ValueError as e:
            print("Error: Please enter valid numeric values where required.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()