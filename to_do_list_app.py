Task = []

Text = input("What name did you use for yuor file. If you don't have one, please create one: ")

try:
    with open(f"{Text}.txt", "r") as f:
        for l in f:
            Task.append(l.strip())          
except FileNotFoundError:
    print("Welcome to to do list app.")    

def veiw_task():
    for number, task in enumerate(Task, start=1):
            print(f"{number}. {task}")

def continue_writing():      
    with open(f"{Text}.txt", "w") as f:
            for line in Task:
                f.write(line + "\n")      

while True:
    
    print()
    print("""     1. Add task
     2. View task
     3. Complete task
     4. Delete task
     5. Delete all task
     6. Quit""")
    
    while True:
        try:
            choice = int(input("\nChoose a section from menu: "))
            break
        except ValueError:
            print("\nPlease choose between 1-5")
            continue
    
    if choice == 1: 
        add = input("\nEnter the task to be added. One at a time: ")
        print()

        Task.append(add)
        continue_writing()
        veiw_task()
        print("-------:)----------")    
       
    elif choice == 2:
        if not Task:
            print("You have no active list")
        else:
            veiw_task()
        
    elif choice == 3:
        veiw_task()

        while True:
            try:
                fin = int(input("\nWhat task number did you finish: ")) - 1
                break
            except ValueError:
                print("\nPlease enter a number: ")

        Task[fin] =  Task[fin] + " *" 
        continue_writing()
        veiw_task()
    elif choice == 4:
        veiw_task()
        print("-------:)----------")    
        
        while True:
            try:
                remove = int(input("\nWhat task number should u like to remove: ")) - 1
                break
            except ValueError:
                print("\nPlease enter a number: ")
                continue
            try:
                Task.pop(remove)
                break
            except IndexError:
                print("Invail number")
        
        continue_writing()
        veiw_task()
        print("-------:)----------")    
    elif choice == 5:
        Task.clear()
        continue_writing()       
        print("Thanks for using the programe!")
        break          
    elif choice == 6:
        print("Thanks for using the programe!")
        continue_writing()
        break
    else:
        print("\nPlease enter a number 1-6")
        
