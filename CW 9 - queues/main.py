
class Queue():
    def __init__(self):
        self.head = 0
        self.tail = 0
        self.size = 5
        self.queueList = [None]*self.size
        self.availible = self.size
    def enqueue(self, value):
        if self.availible == 0:
            print("You can't add anything, the Queue is full.")
        else:
            self.queueList[self.tail] = value
            self.tail = (self.tail + 1) % self.size
            # - this is used to make the cycle of going back to the beginning after the queue ends easier
            # - MOD (%) : is to find the REMAINDER after doing division and give that value
            self.availible -= 1
    def dequeue(self):
        if self.availible == self.size:
            print("The queue is empty, there is nothing to remove")
        else:
            self.queueList[self.head] = None
            self.head = (self.head + 1) % self.size
            self.availible += 1
    def displayQueue(self):
        print(self.queueList)
    def displayHead(self):
        print(f"The head of the queue is at {self.head}.")
    def displayTail(self):
        print(f"The tail of the queue is at {self.tail}.")
    
queue = Queue()
queue.enqueue(1)
queue.enqueue(3)
queue.enqueue(5)
queue.displayQueue()
queue.dequeue()
queue.displayQueue()
queue.displayHead()
queue.displayTail()
