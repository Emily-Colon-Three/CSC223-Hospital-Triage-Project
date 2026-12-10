"""A priority queue ADT which is built from heapq functions heappush and heappop, used to
add and remove patients from the triage system while taking into account their severity
level and the order in which they arrived."""
from heapq import heappush, heappop

class TriageSystem:
    # Initializes empty TriageSystem object, containing an empty queue and an arrival
    # counter set to 0 by default. Takes no arguments.
    def __init__(self):
        self.__queue = []
        self.__arrivals = 0

    # Adds a patient to the heap using heappush, taking the arguments of name and severity
    # To create a new patient. Input is validated, ensuring patient name and severity are
    # valid.
    def add_patient(self, name, severity: int):
        if name is None:
            raise ValueError("Patient must have a name.")
        if name is not str:
            raise ValueError("Patient name must be a string.")
        if severity < 1 or severity > 5:
            raise ValueError("Patient severity must be between 1 and 5.")

        heappush(self.__queue, (-severity, self.__arrivals, name))
        return

    # Gets the next patient from the queue, taking their entry off of it and returning.
    # If the heap is empty, None is returned. No arguments.
    def process_next(self):
        if self.is_empty():
            return None
        return heappop(self.__queue) # Removes and returns the topmost patient by priority

    def size(self):
        return len(self.__queue)

    def is_empty(self):
        return len(self.__queue) == 0