
# Read Todo List

def load_task():
    try: 
         with open("todolist.txt", "r") as file:
          return[line.strip() for line in file.readlines()]
    except FileNotFoundError:
            return []
    
 # Write the todo List (Save the Changes)  
  
def save_task(todolist):
     with open("todolist.txt", "w") as file:
          for item in todolist:
               file.write(item + "\n")

# Continue Function
 
def task_continue():
    x = input("Do you want to Continue (yes/no): ")
   
    if(x=="yes"):
        print("\n")
        return True   
    elif(x=="no"):
        print("----------------------------------")
        print("Thanks for Using Todo List App 🙏 ")
        print("----------------------------------\n")
        return False
    else:
        print("Invalid Option 🫤 Try Again 🫥")
        return True
          
todoList =load_task()

print("\n")
print("\tPython Mini Project - Mohanapriya Sivalingam")
print("\t➖➖➖➖➖➖➖➖➖➖➖➖➖➖➖➖➖➖➖➖➖➖➖")
print("\n")
print("📋 To-Do List")
print("➖➖➖➖➖➖➖")



while True:
    print("\t1️⃣  Add List")
    print("\t2️⃣  Remove List")
    print("\t3️⃣  Edit List")
    print("\t4️⃣  View")
    print("\t5️⃣  Exit")
    
    print("")
    choice = input("Enter Your Choice: ")

#Add todo List

    if choice=="1":
        count = int(input("Enter Number of Item to Add: "))
        for i in range (count):
            list1 = input(f"Enter Item {i+1} : ")
            todoList.append(list1)  
        save_task(todoList) 
        print(f"LIst Added Successffully 👍")
        print(f"Total Item In List {count}.")
        print("------------------------------------\n")
        if not task_continue():
            break

#Remove Todo List

    elif choice=="2":
        if not todoList:
            print("List Is Empty 🫤")
        else:
            for i in range(len(todoList)):
                print(f"{i + 1}. {todoList[i]}")
        
            item = int(input("Enter Item Number to Remove: "))
            
            if 1<= item <= len(todoList):
                removed = todoList.pop(item-1)
                save_task(todoList)
                print(f"{removed}: List Item Removed Successfully 👍")
            else:
                print("Item not found 😐")
            print("--------------------------------------\n")
        if not task_continue():
            break
        

# Edit Todo List
        
    elif choice =="3":
        if not todoList:
            print("List is Empty 🫤")
        else:
            for i in range(len(todoList)):
                print(f"{i + 1}. {todoList[i]}")

            item=int(input("Enter Item Number to Edit: "))
            if 1 <= item <= len(todoList):
                new_item = input("Enter new List Item: ")
                todoList[item-1]=new_item
                save_task(todoList)
                print("List Item Edited Sussfully 👍")
            else:
                print("Item not found 😐")
            print("--------------------------------------\n")
        if not task_continue():
            break  
                

#View Todo List
    elif choice =="4":
        if not todoList:
            print("List is Empty 🫤 ")
        else:
            print("\t📋 Your Todo List Items ❤️")
            print("\t➖➖➖➖➖➖➖➖➖➖➖➖➖\n")
            for i in range(len(todoList)):
        
                print(f"{i + 1}. {todoList[i]}")
        print("--------------------------------------\n")
        if not task_continue():
            break
        
#Exit  
#      
    elif choice =="5":
        print("----------------------------------")
        print("Thanks for Using Todo List App 🙏 ")
        print("----------------------------------\n")
        
        break
    else:
        print("Invalid Option 🫤 Try Again 🫥")
        print("--------------------------------------\n")
       
    print("\n")