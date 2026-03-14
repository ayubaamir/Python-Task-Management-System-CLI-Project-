# create an empty list to store tasks
tasks = []

# display welcome message when the program starts
print("Welcome to the Task Management System!")

# ask the user how many tasks they want to add
total_tasks = int(input("Enter how many tasks you want to add: "))

# loop will run according to the number of tasks entered by the user
for i in range(1, total_tasks + 1):

    # ask the user to enter the task name
    task_name = input(f"Enter the name of task {i}: ")

    # add the task into the list
    tasks.append(task_name)

# display all the tasks added by the user
print(f"Today's tasks are: {tasks}")


# start an infinite loop so the program keeps running
while True:

    # show menu options to the user
    # 1 = add task
    # 2 = update task
    # 3 = delete task
    # 4 = exit program
    operation = int(input("\nEnter\n1- Add\n2- Update\n3- Delete\n4- Exit\n"))

    # if the user enters 1, a new task will be added
    if operation == 1:

        # ask the user to enter the task name they want to add
        add = input("Enter the task you want to add: ")

        # add the new task to the list
        tasks.append(add)

        # show confirmation message
        print(f"Task {add} has been successfully added")


    # if the user enters 2, a task will be updated
    elif operation == 2:

        # ask which task the user wants to update
        update_val = input("Enter the task you want to update: ")

        # check if the task exists in the list
        if update_val in tasks:

            # ask for the new task name
            up = input("Enter the new task name: ")

            # find the position (index) of the old task
            index = tasks.index(update_val)

            # replace the old task with the new task
            tasks[index] = up

            # show success message
            print(f"Task updated to {up}")

        else:
            # if the task does not exist
            print("Task not found")


    # if the user enters 3, a task will be deleted
    elif operation == 3:

        # ask which task the user wants to delete
        delete_val = input("Enter the task you want to delete: ")

        # check if the task exists in the list
        if delete_val in tasks:

            # remove the task from the list
            tasks.remove(delete_val)

            # show confirmation message
            print("Task deleted successfully")

        else:
            # if the task is not found
            print("Task not found")


    # if the user enters 4, the program will stop
    elif operation == 4:

        # show exit message
        print("Program stopped")

        # break the loop and end the program
        break


    # if the user enters an invalid number
    else:

        # show error message
        print("Invalid input")


    # display the current list of tasks after every operation

    print(f"Current tasks: {tasks}")
