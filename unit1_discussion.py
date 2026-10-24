"""
===========================================================
Unit 1 DISCUSSION: Python OOP, Namespaces, and Copying
===========================================================

INSTRUCTIONS:
In this assignment, you will build and explore object-oriented programming (OOP) concepts in Python.
You are provided with starter code containing TODO sections. Your task is to complete, modify, and
analyze the code to demonstrate understanding of inheritance, namespaces, and object copying.
"""


from copy import copy, deepcopy


# TODO 1:
# Create a parent class.
#
# Requirements:
# - Include at least one class variable.
# - Include at least two instance variables.
# - Include a constructor (__init__).
# - Include a method that returns or displays information about the object.
#
# Replace the pass statement with your implementation.


class ParentClass:
    # Class variable shared by all employees
    organization = "Cybersecurity Department"

    def __init__(self, name, employee_id):
        # Instance variables unique to each employee
        self.name = name
        self.employee_id = employee_id

    def display_info(self):
        return f"Employee: {self.name}, ID: {self.employee_id}"


# TODO 2:
# Create a child class that inherits from the parent class.
#
# Requirements:
# - Use inheritance.
# - Add at least one new class variable.
# - Add at least two new instance variables.
# - Add at least one new method.
# - Override a method from the parent class.
#
# Replace the pass statement with your implementation.


class ChildClass(ParentClass):
    # Class variable specific to cybersecurity analysts
    department = "Security Operations Center"

    def __init__(self, name, employee_id, specialty, clearance):
        # Inherit the parent class constructor
        super().__init__(name, employee_id)

        # New instance variables for the child class
        self.specialty = specialty
        self.clearance = clearance
        self.incidents = []

    def display_info(self):
        # Override the parent method
        return (f"{super().display_info()}, "
                f"Specialty: {self.specialty}, "
                f"Clearance: {self.clearance}")

    def add_incident(self, incident):
        # Record a cybersecurity incident
        if not isinstance(incident, str) or not incident.strip():
            raise ValueError("Incident description cannot be empty.")
        self.incidents.append(incident.strip())


# TODO 3:
# Create a function that demonstrates class namespaces and instance namespaces.
#
# Your function should:
# - Create at least two objects of the child class.
# - Access a class variable through the class itself.
# - Access the same class variable through an object.
# - Add a new attribute to only one object after it is created.
# - Display each object's namespace using __dict__.
# - Display information about the class namespace.


def demonstrate_namespaces():
    print("\n=== Namespace Demonstration ===")

    # Create two cybersecurity analyst objects
    analyst1 = ChildClass("Alex", 101, "Network Security", "Secret")
    analyst2 = ChildClass("Jordan", 102, "Cloud Security", "Secret")

    # Access a class variable through the class and an object
    print("Class organization:", ParentClass.organization)
    print("Object organization:", analyst1.organization)

    # Add an attribute to only one analyst
    analyst1.shift = "Night Shift"

    # Display the individual object namespaces
    print("Analyst 1 namespace:", analyst1.__dict__)
    print("Analyst 2 namespace:", analyst2.__dict__)

    # Display class namespace information
    print("Child class variables:", ChildClass.department)
    print("Child class namespace:", list(ChildClass.__dict__.keys()))


# TODO 4:
# Create a function that demonstrates shallow copying and deep copying.
#
# Requirements:
# - Create an object that contains nested mutable data.
# - Create a shallow copy.
# - Create a deep copy.
# - Modify the original object's nested data.
# - Display the original object, shallow copy, and deep copy.
# - Use comments to explain the difference between shallow and deep copying.


def demonstrate_copying():
    print("\n=== Copy Demonstration ===")

    # Create an analyst with nested mutable incident data
    original = ChildClass("Taylor", 103, "Incident Response", "Secret")
    original.incidents = [
        {"type": "Phishing", "actions": ["Investigate", "Block sender"]}
    ]

    # Shallow copy shares references to nested mutable objects
    shallow = copy(original)

    # Deep copy creates independent copies of nested objects
    deep = deepcopy(original)

    # Modify a nested list inside the original object
    original.incidents[0]["actions"].append("Reset password")

    print("Original incidents:", original.incidents)
    print("Shallow copy incidents:", shallow.incidents)
    print("Deep copy incidents:", deep.incidents)

    # Confirm the shallow copy shares nested data
    print("Shallow copy shares incident list:",
          original.incidents is shallow.incidents)

    # Confirm the deep copy has its own incident list
    print("Deep copy has independent incident list:",
          original.incidents is not deep.incidents)

# TODO 5:
# Complete the main function.
#
# Requirements:
# - Create at least one object from the parent class.
# - Create at least one object from the child class.
# - Demonstrate inheritance by calling methods.
# - Call your namespace demonstration function.
# - Call your copy demonstration function.


def main():
    print("=== Unit 1 OOP Assignment ===")

    # Create and test a parent class object
    print("\n=== Parent Class ===")
    employee = ParentClass("Morgan", 100)
    print(employee.display_info())

    # Create and test a child class object
    print("\n=== Child Class ===")
    analyst = ChildClass("Yaya", 101, "Cybersecurity", "Secret")
    print(analyst.display_info())

    # Test the student-created incident tracking extension
    print("\n=== Incident Tracking Extension ===")
    analyst.add_incident("Suspicious login detected")
    analyst.add_incident("Potential phishing email")
    print("Recorded incidents:", analyst.incidents)

    # Demonstrate graceful error handling
    try:
        analyst.add_incident("")
    except ValueError as error:
        print("Handled invalid incident:", error)

    # Run the namespace and copying demonstrations
    demonstrate_namespaces()
    demonstrate_copying()


if __name__ == "__main__":
    main()
