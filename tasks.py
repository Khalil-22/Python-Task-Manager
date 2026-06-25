
tasks = []
while True:
     print("1. Add a task")
     print("2. Show all tasks")
     print("3. Quit")
     abc=int(input("Choose an option(1/2/3) : "))
     if abc == 1:
        task=input("Choose a task : ")
        tasks.append(task)
        print("Task added successfully")
     elif abc == 2:
        print("Your Tasks: ")
        for task in tasks:
          print(task)
     elif abc == 3:
         exit()
     else:
        print("Invalid option")
