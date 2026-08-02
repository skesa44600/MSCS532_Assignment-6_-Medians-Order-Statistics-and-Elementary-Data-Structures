"""
PART 2: ELEMENTARY DATA STRUCTURES
This file contains basic implementations of common data structures from scratch.
"""

class ArrayOperations:
    """
    Demonstrates basic operations on a standard Array (List in Python).
    Arrays have O(1) access but O(n) insertion/deletion due to shifting.
    """
    @staticmethod
    def insert(arr, index, element):
        # Adds an element at a specific index. Python's list.insert handles the shifting.
        arr.insert(index, element)
        return arr

    @staticmethod
    def delete(arr, index):
        # Removes an element at a specific index.
        if 0 <= index < len(arr):
            arr.pop(index)
        return arr

    @staticmethod
    def access(arr, index):
        # Accesses an element by its index. This is very fast (O(1)).
        return arr[index] if 0 <= index < len(arr) else None

class Stack:
    """
    A Stack follows the LIFO (Last-In, First-Out) principle.
    Imagine a stack of books: you add to the top and take from the top.
    """
    def __init__(self):
        # We use a Python list as the underlying storage
        self.stack = []

    def push(self, item):
        # Adds an item to the top of the stack. O(1) time.
        self.stack.append(item)

    def pop(self):
        # Removes and returns the top item. O(1) time.
        if not self.is_empty():
            return self.stack.pop()
        return "Stack is empty"

    def is_empty(self):
        # Checks if the stack has no items.
        return len(self.stack) == 0

    def peek(self):
        # Returns the top item without removing it.
        return self.stack[-1] if not self.is_empty() else None

class Queue:
    """
    A Queue follows the FIFO (First-In, First-Out) principle.
    Imagine a line at a store: the first person in is the first person served.
    """
    def __init__(self):
        # We use a Python list as the underlying storage
        self.queue = []

    def enqueue(self, item):
        # Adds an item to the back of the queue. O(1) time.
        self.queue.append(item)

    def dequeue(self):
        # Removes and returns the front item. O(n) time for standard list pop(0).
        if not self.is_empty():
            return self.queue.pop(0)
        return "Queue is empty"

    def is_empty(self):
        # Checks if the queue has no items.
        return len(self.queue) == 0

class Node:
    """A single 'link' in a Linked List."""
    def __init__(self, data):
        self.data = data    # The actual information we want to store
        self.next = None    # A pointer to the next node in the list

class LinkedList:
    """
    A Singly Linked List is a series of nodes where each points to the next.
    Great for O(1) insertion at the head, but O(n) for access.
    """
    def __init__(self):
        self.head = None    # The start of the list

    def insert(self, data):
        # Adds a new node at the very beginning of the list. O(1) time.
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def delete(self, key):
        # Removes the first node that contains the given 'key'. O(n) time.
        temp = self.head
        
        # Case 1: The head node itself holds the key
        if temp is not None:
            if temp.data == key:
                self.head = temp.next
                temp = None
                return
        
        # Case 2: Search for the key in the rest of the list
        while temp is not None:
            if temp.data == key:
                break
            prev = temp
            temp = temp.next
        
        # If key was not found
        if temp == None:
            return
            
        # Unlink the node from the list
        prev.next = temp.next
        temp = None

    def traverse(self):
        # Walks through the entire list and returns the data as a list. O(n) time.
        elements = []
        curr = self.head
        while curr:
            elements.append(curr.data)
            curr = curr.next
        return elements

# Testing the implementations
if __name__ == "__main__":
    print("--- Data Structures Test ---")
    
    # Stack Test
    s = Stack()
    s.push(10)
    s.push(20)
    print(f"Stack Peek: {s.peek()}")
    print(f"Stack Pop: {s.pop()}")

    # Queue Test
    q = Queue()
    q.enqueue("First")
    q.enqueue("Second")
    print(f"Queue Dequeue: {q.dequeue()}")

    # Linked List Test
    ll = LinkedList()
    ll.insert(5)
    ll.insert(10)
    ll.insert(15)
    print(f"Linked List Traversal: {ll.traverse()}")
    ll.delete(10)
    print(f"Linked List after deleting 10: {ll.traverse()}")
