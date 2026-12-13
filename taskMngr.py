import os

#file to store the tasks like a local db 
FILE_NAME= "tasks.txt"
 #for loading the tasks from the file 
def load_task():
     tasks={}
     if os.path.exists(FILE_NAME):
            with open(FILE_NAME,"r") as file:
                for line in file:
                    task_id,title,status= line.strip().split(" | ")
                    tasks[int(task_id)]={"title":title,"status":status}
     return tasks
 
 # save task to file 
def save_task(tasks):
    with open(FILE_NAME,"w")as file:
        for task_id, task in tasks.items():
            file.write(f"{task_id} | {task['title']} | {task['status']}\n")
            
#for adding a new tsak
def add_task(tasks):
    title=input("Enter task titile preetesh : ")
    task_id= max(tasks.keys(),default=0)+1
    tasks[task_id]={"title":title, "status":"incomplete"}
    print(f"Task '{title}' added!")
    
    
    
#for viewing all the tasks 
def view_task(tasks):
    if not tasks:
        print("No task available preeetes")
    else:
         for task_id, task in tasks.items():
             print(f"[{task_id}] {task['title']} - {task['status']}")
             
# for markig the task as complete 
def mark_taskComplete(tasks):
    task_id =int(input("Enter task ID to mark as complete : "))
    if task_id in tasks:
        tasks[task_id]["status"]="Complete"
        print(f"Task '{tasks[task_id]['title']} ' marked as complete!")
    else:
        print(f"Task id '{task_id}' not found")
        
#delete a task
def delete_task(tasks):
    task_id= int(input("Enter the task id to Delete : "))
    if task_id in tasks:
        deleted_task=tasks.pop(task_id)
        print(f" Task '{tasks[task_id]['title']}' deleted! ")
    else :
        print(f"Task-Id -'{task_id}' not found ")
        
        
#Main menu display all the takss 
def main():
    tasks =load_task()
    while True:
        print("\nTask Manager menu: ")
        print("1. Add Task")
        print("2. View Task")
        print("3, Mark Task as Complete")
        print("4. Delete Task")
        print("5. Exit")
        choice =input("Enter your choice Boss: ")
        
        if choice =="1":
            add_task(tasks)
        elif choice =="2":
            view_task(tasks)
        elif choice=="3":
            mark_taskComplete(tasks)
        elif choice=="4":
            delete_task(tasks)
        elif choice=="5":
            save_task(tasks)
            print("  goodbye"  )
            print("__from preetesh")
            break
        else:
            print("Invalid choice. Please try again.")
            
#in python to run the main function i/we use this 
if __name__ =="__main__":
    main()