"""
===========================================================
UNIT 2 DISCUSSION: STACKS AND QUEUES (PYTHON)
===========================================================

OVERVIEW:
This assignment introduces two fundamental data structures:
the Stack (LIFO) and the Queue (FIFO).

You will complete, modify, and extend the starter code while
explaining key concepts through comments and improved output.
"""

from collections import deque



class Stack:
    def __init__(self):
        # TODO (Student): Create the internal data structure for the stack.
        # Hint: A Python list can be used to store stack values.
        self.items = []

    def push(self, value):
        # TODO (Student): Add value to the stack.
        # Add a short comment explaining why this operation supports LIFO behavior.
        # New actions go on top of the stack.
        self.items.append(value)

    def pop(self):
        # TODO (Student): Remove and return the most recently added value.
        # Improve or explain empty-stack handling.
        # What should happen if the stack is empty?
        if self.is_empty():
            return "No actions to undo."
        # LIFO removes the newest action first.
        return self.items.pop()

    def peek(self):
        # TODO (Student): Return the top value without removing it.
        # Add a comment explaining what peek does.
        if self.is_empty():
            return "No actions available."
        return self.items[-1]

    def is_empty(self):
        # TODO (Student): Return True if the stack has no values.
        return len(self.items) == 0


class Queue:
    def __init__(self):
        # TODO (Student): Create the internal data structure for the queue.
        # Hint: collections.deque is useful for efficient queue operations.
        self.items = deque()

    def enqueue(self, value):
        # TODO (Student): Add value to the back of the queue.
        # Add a short comment explaining why this operation supports FIFO behavior.
        # New tickets are added at the back of the queue.
        self.items.append(value)

    def dequeue(self):
        # TODO (Student): Remove and return the value from the front of the queue.
        # Explain or improve empty-queue handling.
        if self.is_empty():
            return "No tickets to process."
        # FIFO removes the oldest ticket first.
        return self.items.popleft()

    def front(self):
        # TODO (Student): Return the front value without removing it.
        # Add a comment explaining what front returns.
        if self.is_empty():
            return "No tickets available."
        return self.items[0]

    def is_empty(self):
        # TODO (Student): Return True if the queue has no values.
        return len(self.items) == 0

def main():
    print("=== UNIT 2: STACKS AND QUEUES ===")

    # ===============================
    # TODO (Student): STACK DEMO
    # ===============================
    # Requirements:
    # 1. Create a Stack object.
    # 2. Add at least 4 values to the stack.
    # 3. Improve the print statements so they clearly explain what is happening.
    # 4. Demonstrate LIFO behavior.
    # 5. Show what happens when pop() is used on an empty stack.
    #
    # Edge Cases:
    # 6. Show what happens when peek() is used on an empty stack.
    # 7. Create a stack with only one item, remove it,
    #    and verify the stack is empty afterward.



    # ===============================
    # STACK DEMO: Cybersecurity action history
    # ===============================
    print("\n=== STACK DEMO ===")

    actions = Stack()

    # Add four actions to demonstrate LIFO
    actions.push("Login detected")
    actions.push("Investigate IP address")
    actions.push("Block suspicious IP")
    actions.push("Reset password")

    print("Most recent action:", actions.peek())

    # LIFO: The last action added is removed first
    while not actions.is_empty():
        print("Undo action:", actions.pop())

    # Test popping and peeking from an empty stack
    print("Empty stack pop:", actions.pop())
    print("Empty stack peek:", actions.peek())

    # Test a stack containing only one item
    single_action = Stack()
    single_action.push("Review alert")
    print("Single action removed:", single_action.pop())
    print("Is single-item stack empty?", single_action.is_empty())

    # ===============================
    # QUEUE DEMO: Cybersecurity support tickets
    # ===============================
    print("\n=== QUEUE DEMO ===")

    tickets = Queue()

    # Add four tickets to demonstrate FIFO
    tickets.enqueue("Reset password")
    tickets.enqueue("Investigate phishing email")
    tickets.enqueue("Update antivirus")
    tickets.enqueue("Check network connection")

    print("Next ticket:", tickets.front())

    # FIFO: The first ticket added is processed first
    while not tickets.is_empty():
        print("Processing ticket:", tickets.dequeue())

    # Test removing and viewing an empty queue
    print("Empty queue dequeue:", tickets.dequeue())
    print("Empty queue front:", tickets.front())

    # Test a queue containing only one item
    single_ticket = Queue()
    single_ticket.enqueue("Unlock account")
    print("Single ticket processed:", single_ticket.dequeue())
    print("Is single-item queue empty?", single_ticket.is_empty())
if __name__ == "__main__":
    main()
