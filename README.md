# Unit 1 Discussion: Python OOP, Namespaces, and Copying

## Overview

This assignment explores object-oriented programming (OOP) concepts in Python, including inheritance, namespaces, and object copying.

## Learning Objectives

- Create parent and child classes
- Use inheritance to extend functionality
- Understand class and instance namespaces
- Demonstrate shallow and deep copying
- Apply object-oriented design principles

## Requirements

Complete all TODO sections in the source code:

1. Create a parent class.
2. Create a child class using inheritance.
3. Demonstrate class and instance namespaces.
4. Demonstrate shallow and deep copying.
5. Create and test objects in `main()`.
6. Add a student-created extension.

## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Compare OOP to procedural programming.
4. Discuss the benefits of maintainability and reusability and apply this managing overhead, practical application development, and future use.



## Implementation Documentation

### Project Overview

This project demonstrated object-oriented programming concepts using a cybersecurity employee management example. The program was developed in Python and included inheritance, class and instance namespaces, shallow copying, deep copying, and error handling.

### Classes and Inheritance

I created a parent class called `ParentClass` that stored an employee's name and identification number. I also created a child class called `ChildClass` that inherited the parent's attributes and added cybersecurity-specific information, including specialty, clearance, and incident records.

The child class overrode the `display_info()` method to provide additional information about each cybersecurity analyst.

### Namespaces

I demonstrated the difference between class and instance namespaces by creating two cybersecurity analyst objects. Both objects accessed the shared organization variable, while a shift attribute was added to only one analyst. I used `__dict__` to display the attributes belonging to each object and the child class.

### Shallow and Deep Copying

I used Python's `copy()` and `deepcopy()` functions to demonstrate how nested mutable data behaved when objects were copied.

After modifying an incident's action list, the shallow copy reflected the change because it shared references to nested objects. The deep copy remained unchanged because it contained independent nested data.

### Student-Created Extension

I implemented an incident tracking method that allowed cybersecurity analysts to record security events. The method validated incident descriptions and raised a `ValueError` when invalid information was provided.

### Testing and Results

I executed the Python program and verified that the parent and child classes, namespaces, copying demonstrations, and incident tracking extension worked as expected.

The program handled an empty incident description without terminating unexpectedly and completed with return code 0.

### Memory Behavior and Maintainability

Each analyst object maintained its own list of incident records. As additional incidents were added, the list required more memory. Shallow copying created a new outer object but reused references to nested mutable data, while deep copying allocated independent nested objects and required additional memory proportional to the copied data.

Using inheritance reduced duplicated code and made the program easier to extend and maintain.

### Lessons Learned

I learned how inheritance allowed classes to share functionality, how namespaces separated class-level and object-level attributes, and how copying affected mutable data. I also gained experience implementing input validation and handling errors without interrupting program execution.
