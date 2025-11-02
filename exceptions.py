class RoomNotFoundError(Exception):
    """Raised when a room with specified ID is not found"""
    pass

class TimeslotAlreadyBookedError(Exception):
    """Raised when attempting to book an already booked timeslot"""
    pass

class RoomAlreadyExistsError(Exception):
    """Raised when attempting to create a room with an ID that already exists"""
    pass