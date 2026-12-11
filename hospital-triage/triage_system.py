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
    # valid. Increments arrival count.
    def add_patient(self, name, severity: int):
        if name is None:
            raise ValueError("Patient must have a name.")
        if name is not type == str:
            raise ValueError("Patient name must be a string.")
        if severity < 1 or severity > 5:
            raise ValueError("Patient severity must be between 1 and 5.")

        heappush(self.__queue, (-severity, self.__arrivals, name))
        self.__arrivals += 1 # Makes sure
        return

    # Gets the next patient from the queue, taking their entry off of it and returning.
    # If the heap is empty, None is returned. No arguments.
    def process_next(self):
        if self.is_empty():
            return None
        return heappop(self.__queue) # Removes and returns the topmost patient by priority

    # Returns the first entry in the queue if it is not empty. If there are no entries,
    # None will be returned.
    def peek_next(self):
        if self.is_empty():
            return None
        return self.__queue[0]

    # Returns the number of entries currently in the queue, in integer form.
    def size(self) -> int:
        return len(self.__queue)

    # Returns a boolean, 1 if the queue has no entries in it, 0 if there are any present.
    def is_empty(self):
        return len(self.__queue) == 0

    # Clears out the priority queue, deleting all entries inside. arrival count remains
    # unchanged, so that it represents the total amount of patients which have arrived.
    def clear(self):
        self.__queue.clear()