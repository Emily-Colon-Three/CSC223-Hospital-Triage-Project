from triage_system import TriageSystem

# This function prints out a summary of a TriageSystem object's current data without
# changing it in any way. Handles empty queues by declaring that such a triage is empty.
# Displays the size of queue, as well as next patient's name, severity, and order arrived.
def print_summary(queue: TriageSystem):
    print("Number of Patients: ", queue.size())
    if not queue.is_empty():
        print("Next Patient: ", queue.peek_next()[2]) # patient name index 2 in tuple
        print("Severity Level of Patient: ", -queue.peek_next()[0]) # negated by default
        print("Order Arrived: ", queue.peek_next()[1] + 1) # Internally, first patient is 0
    else:
        print("There are no patients waiting currently.")

triage = TriageSystem()

print("Empty State:\n")
print_summary(triage)

print("\nAdding low severity patient, than high severity one:\n")
triage.add_patient("Abbie", 1)
triage.add_patient("Robin", 4)
print_summary(triage)

print("\nAdding your own patient, then processing until empty:\n")

patient_name = input("What will be their name? ")
patient_severity = int(input("On a scale of 1 to 5, how dire is their condition? "))
triage.add_patient(patient_name, patient_severity)

# All patients processed
print("First patient processed: ", triage.process_next()[2]) # Only displaying name
print("Second patient processed: ", triage.process_next()[2])
print("Third patient processed: ", triage.process_next()[2])

print("\nState of Hospital Triage now:\n")
print_summary(triage)