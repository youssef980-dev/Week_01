tasks=[]
print("Welcome to The To-do App")
while True:
    print("*****************************") 
    print("Chose an option :")
    print("1:Add task ")
    print("2:View Tasks")
    print("3:Delet Task")
    print("4:Exit")
    choice=input("Enter Your chioce (1-4) :")
    if choice=="1":
        print("Add Your task")
        value=input()
        tasks.append(value)
        print("The task have been added✅")

    elif choice=="2":
        if len(tasks)==0:
          print("You don't have any tasks yet") 
        else:        
         print("Your tasks that you entered 🔽")
         i=1
         for task in tasks:
                print(i,task)
                i+=1
    elif choice=="3":
        if len(tasks)==0:
          print("You don't have any tasks yet") 
        else:        
         print("Your tasks that you entered 🔽")
         i=1
         for task in tasks:
                print(i,task)
                i+=1
         index=int(input("Enter the number of the task you want to delet :"))
         if index>=1 and index<=len(tasks):
            deleted_task=tasks.pop(index-1)
            print(f"The task '{deleted_task}' has been deleted✅")
         else:
            print("Invalid task number")
    elif choice=="4":
        print("Good bye")
        break        
             