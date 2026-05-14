class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class Single:
    def __init__(self):
        self.head = None

    def insert_at_end(self, data):
        nn = Node(data)
        temp=self.head
        while temp.next:
             temp=temp.next
        temp.next=nn
    def display(self):
        temp = self.head
        if self.head is None:
            print("Empty")
        while temp:
                print(temp.data, "-->", end=" ")
                temp = temp.next
a = Single()
n1 = Node(10)
a.head = n1
n2 = Node(20)
n1.next = n2
n3 = Node(30)
n2.next = n3
a.insert_at_end(40)
a.insert_at_end(50)
a.display()
