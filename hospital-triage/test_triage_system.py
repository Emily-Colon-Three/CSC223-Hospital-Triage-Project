import unittest
from triage_system import TriageSystem

# Tests that Triage system orders patients in queue by severity, using the process_next()
# function to check that the patients are processed by highest severity first.
class SeverityPriorityTest(unittest.TestCase):
    def setUp(self):
        self.pq = TriageSystem()
        self.pq.add_patient("Abbie", 2)
        self.pq.add_patient("Robert", 4)
        self.pq.add_patient("Lewis", 5)

    def test_order(self):
        self.assertEqual("Lewis", self.pq.process_next()[2]) # Index used to get name
        self.assertEqual("Robert", self.pq.process_next()[2])
        self.assertEqual("Abbie", self.pq.process_next()[2])

# Tests that adding patients prioritizes patients of equal severity by the order in which
# they arrived, while still ordering by severity first and foremost.
class OrderArrivalTest(unittest.TestCase):
    def setUp(self):
        self.pq = TriageSystem()
        self.pq.add_patient("Allison", 2)
        self.pq.add_patient("Randy", 2)
        self.pq.add_patient("Landon", 4)
        self.pq.add_patient("Ulysses", 4)

    def test_order(self):
        self.assertEqual("Landon", self.pq.process_next()[2])
        self.assertEqual("Ulysses", self.pq.process_next()[2])
        self.assertEqual("Allison", self.pq.process_next()[2])
        self.assertEqual("Randy", self.pq.process_next()[2])

# Tests that peeking at queue does not pop off that entry, and the size and top entry
# remain consistent.
class PeekTest(unittest.TestCase):
    def setUp(self):
        self.pq = TriageSystem()
        self.pq.add_patient("Andy", 1)
        self.pq.add_patient("Rachel", 3)

    def test_peek(self):
        self.assertEqual("Rachel", self.pq.peek_next()[2])
        self.assertEqual("Rachel", self.pq.peek_next()[2]) # nothing should change
        self.assertEqual(2, self.pq.size())

# Tests that, with an empty queue, is_empty() returns True, and that both process_next()
# and peek_next() return None rather than running into an error.
class EmptyQueueTest(unittest.TestCase):
    def test_empty(self):
        self.pq = TriageSystem()

        self.assertEqual(True, self.pq.is_empty())
        self.assertIsNone(self.pq.process_next())
        self.assertIsNone(self.pq.peek_next())

# Tests that invalid input with add_patient() raised the appropriate errors, and that
# queue is still empty afterward. Tests invalid severity and name.
class InvalidEntryInputTest(unittest.TestCase):
    def setUp(self):
        self.pq = TriageSystem()

    def test_invalid_severity(self):
        with self.assertRaises(ValueError):
            self.pq.add_patient("Emily", 0) # < 1
        with self.assertRaises(ValueError):
            self.pq.add_patient("Constantia", -1) # shouldn't count as 1
        with self.assertRaises(ValueError):
            self.pq.add_patient("Alorah", 6) # > 5

        self.assertEqual(0, self.pq.size())

    def test_invalid_name(self):
        with self.assertRaises(ValueError): # Name is empty
            self.pq.add_patient("", 0)
        with self.assertRaises(ValueError): # Name is not string
            self.pq.add_patient(1, 0)

        self.assertEqual(0, self.pq.size())

# Tests that a queue formerly holding patients will be considered empty after having all
# patients removed, then tries the tests after calling self.pq.clear() instead.
class EntryRemovalTest(unittest.TestCase):
    def setUp(self):
        self.pq = TriageSystem()
        self.pq.add_patient("Adriel", 1)
        self.pq.add_patient("Richard", 3)
        self.pq.add_patient("Lenny", 4)

    def test_manual_removal(self):
        # Emptying out queue with 3 removals
        self.pq.process_next()
        self.pq.process_next()
        self.pq.process_next()
        self.assertEqual(0, self.pq.size())
        self.assertEqual(True, self.pq.is_empty())

    def test_clear(self):
        self.pq.clear()
        self.assertEqual(0, self.pq.size())
        self.assertEqual(True, self.pq.is_empty())