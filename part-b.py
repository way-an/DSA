import heapq
from itertools import count
from dataclasses import dataclass, field

@dataclass(order = True)
class Ticket: 
    priority : int 
    sequence : int
    ticket_id : str = field(compare=False)
    task : str = field(compare=False)


class PriorityQueue: 
    def __init__(self):
        self.tasks = []
        self.counter = count()

    def enqueue(self, ticket_id, task, priority):
        order = next(self.counter)
        ticket_id = f"T{order+1 :02d}"
        ticket = Ticket(priority, order, ticket_id, task)
        heapq.heappush(self.tasks, ticket)

    def dequeue(self): 
        if self.is_Empty(): 
            raise IndexError("Cannot dequeue : Priority queue is empty")
        return heapq.heappop(self.tasks)
        
    def is_Empty(self):
        return self.size() == 0

    def size(self): 
        return len(self.tasks) 

    def peek(self): 
        if self.is_Empty(): 
            raise IndexError("Cannot Peek : Priority queue is empty")
        return self.tasks[0]


def run_test(name, ticket, expected):
    pq = PriorityQueue()
    for t in ticket: 
        pq.enqueue(*t)

    actual = []
    while not pq.is_Empty(): 
        actual.append(pq.dequeue().ticket_id)
    if actual == expected: 
        status = "Pass"
    else: 
        status = "Fail"

    print(f"{name}\nInput: {[t[0] + '(P' + str(t[2]) + ')' for t in ticket]}"
          f"\nExpected : {expected}\nActual: {actual}\nResult   : {status}\n")



def main():
    pq = PriorityQueue()


    run_test("Test 1: equal priority",
             [("T01", "Reset lecturer account password", 2), ("T02", "Printer connectivity problem", 2), ("T03", "LMS login failure", 2)],
             ["T01", "T02", "T03"])

    """
    run_test("Test 2: mixed priorities",
             [("T01", "Reset lecturer account password", 2),
              ("T02", "University server outage", 1),
              ("T03", "Install laboratory software", 3),
              ("T04", "LMS login failure", 2),
              ("T05", "Core network switch failure", 1),
              ("T06", "Request general IT information", 3),
              ("T07", "Printer connectivity problem", 2)],
             ["T02", "T05", "T01", "T04", "T07", "T03", "T06"])

    """
# Test for empty queue
    '''
    try: 
        pq.dequeue()
        print("Test : Fail (no error raised)")
    except IndexError as e: 
        print(f"Test : empty queue -> '{e}' PASS")
    '''
    '''
    pq.enqueue("T01", "Request general IT information", 3 )
    work = pq.dequeue().ticket_id == "T01" and pq.is_Empty()
    print(f"Test : single ticket test\n{'PASS' if work else 'FAIL'}")
    '''

    #Test for remove and add to queue
    '''
    pq.enqueue("T01", "LMS login failure", 2)
    pq.enqueue("T02", "Printer connectivity problem", 2)
    pq.dequeue()
    pq.enqueue("T03", "University server outage", 1)
    pq.enqueue("T04", "Reset lecturer account password", 2)

    order = [pq.dequeue().ticket_id for i in range(pq.size())]
    print(f"Test : insert after removal\nExpected ['T03', 'T02', 'T04']\n"
          f"Actual {order}\nStatus: {'PASS' if order == ['T03', 'T02', 'T04'] else 'FAIL'}")

'''

if __name__ == "__main__": 
    main()
