import csv
from exceptions import RoomNotFoundError, TimeslotAlreadyBookedError, RoomAlreadyExistsError
from room import Room

class BookingSystem:
    def __init__(self):
        self.rooms = {}
        self._load_rooms()
    
    def _load_rooms(self):
        """Load rooms from CSV files"""
        for file in ["default_rooms.csv", "bookings_final_state.csv"]:
            try:
                with open(file, 'r') as f:
                    for row in csv.DictReader(f):
                        if row['room_no'] in self.rooms:
                            if row['booked_hours']:
                                self.rooms[row['room_no']].booked_hours = set(map(int, row['booked_hours'].split(";")))
                        else:
                            self.rooms[row['room_no']] = Room.from_csv_row(**row)
            except FileNotFoundError:
                continue
    
    def save_to_csv(self):
        """Save current state to CSV file"""
        with open("bookings_final_state.csv", 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['room_no', 'building', 'capacity', 'booked_hours'])
            for room in self.rooms.values():
                writer.writerow(room.to_csv_row())

    def add_room(self, room_no, building, capacity):
        if room_no in self.rooms:
            raise RoomAlreadyExistsError(f"Room {room_no} already exists")
        if not isinstance(capacity, (int, str)) or int(capacity) <= 0:
            raise ValueError("Capacity must be a positive number")
        self.rooms[room_no] = Room(room_no, building, capacity)

    def get_room(self, room_no):
        if room_no not in self.rooms:
            raise RoomNotFoundError(f"Room {room_no} not found")
        return self.rooms[room_no]

    def book_room(self, room_no, hour):
        self.get_room(room_no).book_room(hour)

    def find_rooms(self, building=None, min_capacity=None, available_hour=None):
        rooms = self.rooms.values()
        if building:
            rooms = [r for r in rooms if r.building.lower() == building.lower()]
        if min_capacity:
            rooms = [r for r in rooms if r.capacity >= min_capacity]
        if available_hour is not None:
            rooms = [r for r in rooms if r.is_available(available_hour)]
        return rooms