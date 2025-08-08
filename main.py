def toDoApp():
    dueTasks = []
    completedTasks = []
    deletedTasks = []
    while True:
        print(
            "Enter 1 to show Due Tasks\nEnter 2 to show Completed Tasks\nEnter 3 to Add a task\nEnter 4 to Exit"
        )
        uChoice = input()

        match uChoice:

            case "1":
                while True:
                    if len(dueTasks) == 0:
                        print("No Task is Due")
                        break
                    else:
                        print("Due Tasks are:")
                        for index, dueTask in enumerate(dueTasks, start=1):
                            print(f"{index} : {dueTask}")
                        try:
                            userInput = int(
                                input(
                                    "Enter 1 to Mark Completed,2 to Delete a task,  0 for main menu:"
                                )
                            )
                            match userInput:
                                case 0:
                                    break
                                case 1:
                                    tasktoMarkCompleted = int(
                                        input(
                                            "Enter task No. you want to mark completed:"
                                        )
                                    )
                                    tasktoMarkCompleted = tasktoMarkCompleted-1
                                    if tasktoMarkCompleted not in range(len(dueTasks)):
                                        print("Task does not exist!")
                                        continue
                                    print(f"{dueTasks[tasktoMarkCompleted]} Marked as Completed")
                                    completedTasks.append(dueTasks[tasktoMarkCompleted])
                                    dueTasks.pop(tasktoMarkCompleted)
                                case 2:
                                    tasktoDelete = int(input("Enter task No. you want to delete:"))
                                    tasktoDelete = tasktoDelete-1
                                    if tasktoDelete not in range(len(dueTasks)):
                                        print("Task does not exist!")
                                        continue
                                    print(f"{dueTasks[tasktoDelete]} is Deleted")
                                    deletedTasks.append(dueTasks[tasktoDelete])
                                    dueTasks.pop(tasktoDelete)
                                case _:
                                    print("Enter Valid option!")
                                    continue
                        except ValueError:
                            print("Enter valid input!")

            case "2":
                if len(completedTasks) == 0:
                    print("No Task is Completed")
                else:
                    for index, completedTask in enumerate(completedTasks, start=1):
                        print(f"{index} : {completedTask}")
            case "3":
                while True:
                    userInput = input("Enter Task you want to add, 0 for main menu:")
                    if userInput == "0":
                        break
                    else:
                        dueTasks.append(str(userInput))
                        print(dueTasks)
            case "4":
                exit()
            case _:
                print("Invalid choice!")
                continue

toDoApp()
