# Author : E.B.I.I.Jayalath
# Student ID : 20242126
# SD 1 Assignment Stage 1
# Date : 03 March 2025

#import statements
from datetime import datetime

# List to store tasks to sublists[task_name, description, priority, due_date]
tasks = []

#Functions for CRUD Operations
def add_task():
    
        task_name = handle_input_taskname()
        
        description = handle_input_description()
        
        priority = handle_input_priority()
        
        due_date = handle_input_date()
        
        task = [task_name, description, priority, due_date] #store as a list
        tasks.append(task) #Add the task to the tasks list
        print(f"Task added successfully.")
        
        
def handle_input_taskname():
    while True:
        try:
            task_name = str(input("Enter the task name:"))
            if not task_name:
                raise ValueError(f"Task name cannot be empty.")
            
            return task_name
        except ValueError as e:
            print(f"Error : {e}")
            

def handle_input_description():
    while True:
        try:
            description = str(input("Enter the description:"))
            if not description:
                raise ValueError(f"Description cannot be empty.")
            
            return description
        except ValueError as e:
            print(f"Error : {e}")
            
            
def handle_input_priority():
    while True:
        try:
            priority = str(input("Enter the priority(High/Medium/Low):"))
            if priority not in ["high","medium","low"]:
                raise ValueError(f"Priority must be one of : high, medium, low")
            
            return priority
        except ValueError as e:
            print(f"Error : {e}")
            
            
def handle_input_date():
    while True:
        try:
            due_date = input("Entet the due date (YYYY-MM-DD):")
            if not due_date.strip:
                raise ValueError(f"Due date cannot be empty.")
            #Validate the date format using date time
            try:
                valid_date = datetime.strptime(due_date, "%Y-%m-%d") #check if the date matches the format
            except ValueError:
                raise ValueError(f"Invalid date format.Please enter the date in YYYY-MM-DD format.")
            
            return valid_date.strftime("%Y-%m-%d")
        
        except ValueError as e:
            print(f"Error : {e}")
            
            

def view_tasks():
    try:
        if len(tasks) == 0:
            print(f"No tasks available.")
        
        else:
            for task in tasks:
                print(f"Task name: {task[0]}, Description: {task[1]}, Priority: {task[2]}, Due date: {task[3]}")
    except ValueError as e:
        print(f"Error : {e}")
            
def update_task():
    try:
        task_name = str(input("Enter the name of the task to update:"))
        if not task_name:
            raise ValueError(f"Task name cannot be empty.")
        
        task_found = False
        for task in tasks:
            if task[0] == task_name: #task[0] is the task name
                task_found = True
                task[1] = str(input("Enter new description:"))
                if not task[1]:
                    raise ValueError(f"Description cannot be empty.")
                
                task[2] = str(input("Enter new priority:"))
                if task[2] not in ["high", "medium", "low"]:
                    raise ValueError(f"Priority must be one of : high, medium, low ")
                
                task[3] = input("Enter the new due date:")
                if not task[3]:
                    raise ValueError(f"Due date cannot be empty.")
                #Validate the new due date
                try:
                    valid_date = datetime.strptime(task[3], "%Y-%m-%d")
                except ValueError:
                    raise ValueError (f"Invalid date format.Please enter the date in DDDD-MM-YY format.")
                
                return valid_date.strftime("%Y-%m-%d")
                
                print(f"Task updated successfully.")
                return
            
            if not task_found:
               print(f"Task not found.")
               
    except ValueError as e:
        print(f"Error : {e}")
        
        
        
def delete_task():
    try:
        task_name = str(input("Enter the of the task to delete:"))
        if not task_name:
            raise ValueError(f"Task name cannot be empty.")
        
        task_found = False
        for task in tasks:
            if task[0] == task_name: #task[0] is the task name
                task_found = True
                tasks.remove(task) #remove the task from the list
                print(f"Task deleted successfully.")
                return
            
            if not task_found:
                print(f"Task not found.")
        
    except ValueError as e:
        print(f"Error:{e}")
        
        
if __name__ == "__main__":
    while True:
        print("Task manager:")
        print("1.Add Tasks")
        print("2.View Tasks")
        print("3.Update Task")
        print("4.Delete Task")
        print("5.Exit")
        
        try:
            choice = int(input("Enter your choice:"))
            if choice < 1 or choice > 5:
                raise ValueError(f"Please enter a valid option between 1 and 5.")
        
        except ValueError as e:
            print(f"Error:{e}")
            continue
        
        if choice == 1:
            add_task()
        elif choice == 2:
            view_tasks()
        elif choice == 3:
            update_task()
        elif choice == 4:
            delete_task()
        elif choice == 5:
            break