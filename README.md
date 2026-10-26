# Unit 2 Discussion: Stacks and Queues

## Overview

This assignment explores two fundamental linear data structures:

- Stack (LIFO)
- Queue (FIFO)

## Learning Objectives

- Implement stack operations
- Implement queue operations
- Understand LIFO and FIFO behavior
- Create edge cases

## Requirements

Complete all TODO sections:

1. Implement stack operations.
2. Implement queue operations.
3. Demonstrate LIFO behavior.
4. Demonstrate FIFO behavior.
5. Create and test edge cases.
6. Create a real-world scenario.

## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Explain the differences between stacks and queues as this relates to real-world applications.
## Implementation Documentation

### Project Overview

For this project, I created a cybersecurity support desk simulation using Python stacks and queues. The program demonstrated how different data structures could be used to organize support tickets and security actions.

### Stack Implementation

I used a Python list to implement a stack. The stack followed Last In, First Out (LIFO), meaning the most recent action was removed first. I implemented the push, pop, peek, and is_empty methods.

### Queue Implementation

I used Python's deque collection to implement a queue. The queue followed First In, First Out (FIFO), meaning the first support ticket received was processed first. I implemented the enqueue, dequeue, front, and is_empty methods.

### Error Handling and Testing

I tested the program using four values in each data structure. I also included tests for empty stacks, empty queues, and single-item structures. Empty operations returned helpful messages instead of causing the program to crash.

The program completed successfully with return code 0.

### Memory Usage

Both the stack and queue required additional memory as more items were added. Their storage requirements grew approximately linearly, or O(n), with the number of items stored. Adding and removing items from the ends used by these implementations generally took O(1) time.

### Lessons Learned

This assignment helped me understand the differences between stacks and queues and how they are used in real-world systems. I learned that stacks are useful for undo operations, while queues are useful for processing tasks in the order they arrive. I also learned how handling empty structures can make programs more reliable.
