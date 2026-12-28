class Assignment: 
        work = "classwork"

        def __init__(self, name, date, done):
            self.date = date
            self.name = name
            self.done = done
assignments = []
def add_assignment(Assignment):    
    assignments.append(Assignment)

def show_assignments():
    for loop in assignments:
         print(loop.name, loop.date, loop.done)

def mark_done(wanted):
    for loop2 in assignments:
         if loop2.name == wanted:
              print("Found")
              loop2.done = True
              return
    print("not found")
         


Assignment_1 = Assignment("Math", "10/30/2026", True)
Assignment_2 = Assignment("Science", "10/20/2026", False)

add_assignment(Assignment_1)
add_assignment(Assignment_2)
show_assignments()
mark_done("Science")
mark_done("History")
show_assignments()