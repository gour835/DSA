class Node:
    def __init__(self, value):
        self.data = value
        self.next = None

class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    def enqueue(self, value):
        new_node = Node(value)

        if self.rear == None:
            self.rear = new_node
            self.front = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node

    def dequeue(self):
        curr = self.front
        self.front = self.front.next
        return curr.data

    def __str__(self):
        curr = self.front
        result = ''
        while curr != None:
            result = result + str(curr.data) + '->'
            curr = curr.next

        return result[:-2]

class myQueue:
    def __init__(self):
        self.front = None
        self.rear = None
        self.n = 0

    def isEmpty(self):
        return self.n == 0
        
    def enqueue(self, x):
        # Add element x to the rear
        new_node = Node(x)
        
        if self.front == None and self.rear == None:
            self.front = new_node
            self.rear = new_node
        else:
            new_node.next = self.rear
            self.rear = new_node
            
        self.n += 1
        
    def dequeue(self):
        # Remove the front element
        if self.rear == None and self.front == None:
            print('queue overflow')
            return 
        
        self.n -= 1
        if self.front == self.rear:
            val = self.front.data
            self.front = None
            self.rear = None
            return val
         
        curr = self.rear
        
        while curr.next.next != None:
            curr = curr.next
        
        # now curr.next is front
        front_node = curr.next
        
        curr.next = curr.next.next # curr.next = None
        
        self.front = curr
        return front_node.data

    def getFront(self):
        # Return front element
        # return -1 if empty
        if self.front == None:
            return -1
        else:
            return self.front.data
        

    def size(self):
        # Return current size
        return self.n


q = Queue()
q.enqueue(7)
q.enqueue(8)
q.enqueue(9)
print(q)

q.dequeue()
print(q)