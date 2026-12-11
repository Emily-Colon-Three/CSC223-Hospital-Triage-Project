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