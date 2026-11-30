''' DSA ASSIGNMENT 1 PART B
Queue uses a binary min-heap, heapq.
Sorts the order of tickets via min-heap's innate ascending sort
Since the queue elements are tuples, the leftmost index of the tuples are taken to sort
If multiple equal values are found, the next index is taken to compare and so on.
heappop() pops leftmost index, unlike pop()

简单化
min-heap 就是说里面的东西是自动 sorted from minimum to maximum 的, 相反就是 max-heap
tuple 是 constant de array, 纯粹用爽，可以用普通 list/array 来取代
dataclass 就是一个专门只装 data 的 class
'''

import heapq
from itertools import count
from dataclasses import dataclass, field

@dataclass(order = True) # compare the field in order using ( <, >, ==)
class Ticket: 
    priority : int 
    sequence : int
    ticket_id : str = field(compare=False) # this field no need to compare
    task : str = field(compare=False)


class PriorityQueue: 
    def __init__(self):
        self.tasks = []
        self.counter = count()

    def enqueue(self, task, priority):
        order = next(self.counter) # automate sequence 
        ticket_id = f"T{order + 1:02d}" # create ticket id using the sequence
        ticket = Ticket(priority, order, ticket_id, task)
        heapq.heappush(self.tasks, ticket)

    def dequeue(self): 
        if self.is_empty(): 
            raise IndexError("Cannot dequeue : Priority queue is empty")
        return heapq.heappop(self.tasks)
        
    def is_empty(self):
        return self.size() == 0

    def size(self): 
        return len(self.tasks) 

    def peek(self): 
        if self.is_empty(): 
            raise IndexError("Cannot Peek : Priority queue is empty")
        return self.tasks[0]

# function to test different scenarios
def run_test(name, ticket, expected):
    pq = PriorityQueue()
    for t in ticket: 
        pq.enqueue(*t)

    actual = []
    while not pq.is_empty(): 
        actual.append(pq.dequeue().ticket_id)
    if actual == expected: 
        status = "Pass"
    else: 
        status = "Fail"

    stored_ticket = []
    for t in ticket : 
        item = t[0] + "(P" + str(t[1]) + ")"
        stored_ticket.append(item)

    print(name)
    print("Input:    ", stored_ticket)
    print("Expected: ", expected)
    print("Actual:   ", actual)
    print("Result:   ", status)


def main():
    pq = PriorityQueue()

    '''
    # Q1 test the system with 3 same priority tickets
    run_test("Test 1: Equal priority",
             [( "Reset lecturer account password", 2), #T01
              ( "Printer connectivity problem", 2),    #T02
              ( "LMS login failure", 2)],              #T03
             ["T01", "T02", "T03"])
    '''

    '''
    # Q2 test the system  with different priority tickets
    run_test("Test 2: mixed priorities",
             [("Reset lecturer account password", 2), #T01
              ("University server outage", 1),        #T02
              ("Install laboratory software", 3),     #T03
              ("LMS login failure", 2),               #T04
              ("Core network switch failure", 1),     #T05
              ("Request general IT information", 3),  #T06
              ("Printer connectivity problem", 2)],   #T07
             ["T02", "T05", "T01", "T04", "T07", "T03", "T06"]) # expected output
    
    '''      

    '''
    # Q3.1 Test for empty queue
    try: 
        pq.dequeue()
        print("Test : Fail (no error raised)")
    except IndexError as e: 
        print(f"Test : empty queue -> '{e}' PASS")
    '''

    '''
    # Q3.2 Empty queue and re-insert
    print("Test: One ticket remaining ")
    print("Current Queue: ", pq.size())
    pq.enqueue("Request general IT information", 3 )
    print("Current Queue: ", pq.size())
    work = (pq.dequeue().ticket_id == "T01" and pq.is_empty())
    if work: 
        print("Status: PASS")
    else: 
        print("Status: FAIL")
    '''
    
    '''
    # Q3.3 Test for remove and add to queue
    print("Test: insert after removal")
    pq.enqueue("LMS login failure", 2)
    pq.enqueue("Printer connectivity problem", 2)
    print(f"Current queue: {pq.size()}")
    pq.dequeue()
    pq.enqueue("University server outage", 1)
    pq.enqueue("Reset lecturer account password", 2)
    print(f"Current queue after dequeue then eqnueue: {pq.size()}")
    order = []
    for i in range(pq.size()):
        hold = pq.dequeue().ticket_id
        order.append(hold)

    print("Expected: ['T03', 'T02', 'T04']")
    print(f"Actual: {order}")
    if order == ['T03', 'T02', 'T04']:
        print("Status: PASS")
    else: 
        print("Status: FAIL")
    '''

if __name__ == "__main__": 
    main()
