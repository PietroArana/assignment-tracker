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
         
def ask_for_assignment():
    name = input("Enter assignment name: ")
    date = input("Enter assignment date: ")
    done = input("Is the assignment done? (y/n): ")
    if done.lower() == "y":
         done = True
    else:
            done = False
    #done = True if done.lower() == 'y' else False
    return Assignment(name, date, done)

while True:
     choice = input("1) to put in a assignment  2) to show assignments 3) to mark done  4) Quit: ")
     if choice == "1":
          a1 = ask_for_assignment()
          add_assignment(a1)

     elif choice == "2":
          show_assignments()

     elif choice == "3":
          mark = input("type exact assignment name: ")
          mark_done(mark)

     elif choice == "4":
          break
     else:
          print("Not an option")



