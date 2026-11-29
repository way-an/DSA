''' DSA ASSIGNMENT 1 PART B
Queue uses a binary min-heap, heapq.
Sorts the order of tickets via min-heap's innate ascending sort
Since the queue elements are tuples, the leftmost index of the tuples are taken to sort
If multiple equal values are found, the next index is taken to compare and so on.
heappop() pops leftmost index, unlike pop()

简单化
min-heap 就是说里面的东西是自动 sorted from minimum to maximum 的, 相反就是 max-heap
tuple 是 constant de array, 纯粹用爽，可以用普通 list/array 来取代
'''

import heapq
import itertools

ERR_EMPTY = "WARNING: Queue is empty!\n"

class Queue:
    def __init__(self):
        # Order as in (Priority, Insertion sequence number, ID, Description) for min-heap to sort properly
        self.items = []
        self.count = itertools.count()

    def enqueue(self, prio: int, desc: str):
        if prio < 1 or prio > 4:
            print("Invalid priority value")
            return None
        insert_seq = next(self.count) + 1
        ticket_id = "T"
        if insert_seq < 10:
            ticket_id += "0"
        ticket_id += str(insert_seq)
        heapq.heappush(self.items, (prio, insert_seq, ticket_id, desc))

    def dequeue(self):
        if self.is_empty():
            return None
        return heapq.heappop(self.items)

    def peek(self):
        if self.is_empty():
            return None
        return self.items[0]
    
    def size(self):
        return len(self.items)
    
    def is_empty(self):
        return self.size() == 0




def test1():
    queue = Queue()

    # for _ in range(0, 7):
    #     prio = int(input("Ticket priority: "))
    #     desc = input("Ticket description: ")
    #     print("")
    #     queue.enqueue(prio, desc)
    queue.enqueue(2, "Inserted first")
    queue.enqueue(2, "Inserted second")
    queue.enqueue(2, "Inserted third")

    for _ in range(0, queue.size()):
        item = queue.dequeue()
        if item == None:
            print("WARNING: Queue is empty!")
            break
        # print(f"Ticket ID: {item[2]}\nDescription: {item[3]}\nPriority: {item[0]}\nInsertion Sequence Number: {item[1]}\n")
        print(f"Ticket ID: {item[2]}\nDescription: {item[3]}\nPriority: {item[0]}\n")


def test2():
    queue = Queue()

    queue.enqueue(2, "Inserted first, priority should be in the LAST 2ND")
    queue.enqueue(1, "Inserted second, priority should be in the 1ST")
    queue.enqueue(4, "Inserted third, priority should be in the LAST")
    queue.enqueue(1, "Inserted fourth, priority should be in the 2ND")
    queue.enqueue(1, "Inserted fifth, priority should be in the 3RD")

    for _ in range(0, queue.size() + 2):    # Intentionally go out of bounds by 2 indices
        item = queue.dequeue()
        if item == None:
            print(ERR_EMPTY)
            break        
        # print(f"Ticket ID: {item[2]}\nDescription: {item[3]}\nPriority: {item[0]}\nInsertion Sequence Number: {item[1]}\n")
        print(f"Ticket ID: {item[2]}\nDescription: {item[3]}\nPriority: {item[0]}\n")


def test3():
    queue = Queue()
    queue.enqueue(2, "initial 1st ticket in the queue")
    queue.enqueue(1, "initial 2nd ticket in the queue")
    queue.enqueue(2, "initial 3rd ticket in the queue")

    for _ in range(0, 2):   # Leave 1 element still in the queue
        item = queue.dequeue()
        if item == None:
            print(ERR_EMPTY)
            break        
        # print(f"Ticket ID: {item[2]}\nDescription: {item[3]}\nPriority: {item[0]}\nInsertion Sequence Number: {item[1]}\n")
        print(f"Ticket ID: {item[2]}\nDescription: {item[3]}\nPriority: {item[0]}\n")

    print("\n<=============== INSERTING NEW TICKETS ==============>\n")

    queue.enqueue(2, "Additional ticket after dequeue")
    queue.enqueue(1, "Additional ticket demonstrating priority is still correct")
    queue.enqueue(2, "Additional ticket demonstrating order is still correct")

    for _ in range(0, queue.size()):
        item = queue.dequeue()
        if item == None:
            print(ERR_EMPTY)
            break        
        # print(f"Ticket ID: {item[2]}\nDescription: {item[3]}\nPriority: {item[0]}\nInsertion Sequence Number: {item[1]}\n")
        print(f"Ticket ID: {item[2]}\nDescription: {item[3]}\nPriority: {item[0]}\n")


def test_final():
    queue = Queue()

    queue.enqueue(2, "Reset lecturer account password")
    queue.enqueue(1, "University server outage")
    queue.enqueue(3, "Install laboratory software")
    queue.enqueue(2, "LMS login failure")
    queue.enqueue(1, "Core network switch failure")
    queue.enqueue(3, "Request general IT information")
    queue.enqueue(2, "Printer connectivity problem")

    for _ in range(0, queue.size() + 1):
        item = queue.dequeue()
        if item == None:
            print(ERR_EMPTY)
            break        
        # print(f"Ticket ID: {item[2]}\nDescription: {item[3]}\nPriority: {item[0]}\nInsertion Sequence Number: {item[1]}\n")
        print(f"Ticket ID: {item[2]}\nDescription: {item[3]}\nPriority: {item[0]}\n")


def main():
    test3()
    
if __name__ == "__main__" : 
    main()



# 1
# 1st ticket with highest priority, 1st pop should be this
# 4
# last priority ticket, this should be LAST pop
# 1      
# another 1 priority duplicate, shld be 2nd
# 2
# middle
# 3
# middle 2nd
