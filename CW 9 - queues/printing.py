
class Queue():
    def __init__(self):
        self.head = 0
        self.tail = 0
        self.printList = []
        self.size = 3
        self.availible = self.size
    def enqueue(self, value):
        if self.availible == 0:
            print("You can not print more documents, the waitlist is full")
        else:
            self.printList.append(value)
            self.tail = (self.tail + 1) % self.size
            self.availible -= 1
    def printing(self):
        while self.printList:
            print(f"Printing {self.printList[self.head]}...")
            self.printList.pop(self.head)
        if self.availible == self.size:
            print("All the printing has finished!")

queue = Queue()
queue.enqueue("Document 1")
queue.enqueue("Document 2")
queue.printing()