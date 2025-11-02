from exceptions import TimeslotAlreadyBookedError

class Room:
    def __init__(self, room_no, building, capacity):
        self.room_no = room_no
        self.building = building
        self.capacity = int(capacity)
        self.booked_hours = set()

    def book_room(self, hour):
        if not 0 <= hour <= 23:
            raise ValueError("Hour must be between 0 and 23")
        if hour in self.booked_hours:
            raise TimeslotAlreadyBookedError(f"Room {self.room_no} is already booked at hour {hour}")
        self.booked_hours.add(hour)
    
    def is_available(self, hour):
        return hour not in self.booked_hours

    def to_csv_row(self):
        return [self.room_no, self.building, str(self.capacity), 
                ";".join(map(str, sorted(self.booked_hours))) if self.booked_hours else ""]

    @classmethod
    def from_csv_row(cls, room_no, building, capacity, booked_hours):
        room = cls(room_no, building, capacity)
        if booked_hours:
            room.booked_hours = set(map(int, booked_hours.split(";")))
        return room
    
    def __str__(self):
        return f"Room {self.room_no} ({self.building}) - Capacity: {self.capacity}"