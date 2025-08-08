# 📝 Python To-Do App (CLI Version)

A simple **Command-Line To-Do Application** written in Python.  
It lets you **add tasks, mark them as completed, delete tasks, and view your task lists** — all from your terminal.

---

## 🚀 Features

- **View Due Tasks** – See all tasks that still need to be done.
- **View Completed Tasks** – Review tasks you’ve finished.
- **Add New Tasks** – Easily add new tasks to your list.
- **Mark Tasks as Completed** – Move tasks from “Due” to “Completed”.
- **Delete Tasks** – Remove tasks from your due list and store them in a deleted list.
- **Simple Menu System** – Easy-to-use number-based navigation.
- **Error Handling** – Handles invalid inputs gracefully.

---

## 🛠️ How It Works

When you run the program, you will see a menu:

```

Enter 1 to show Due Tasks
Enter 2 to show Completed Tasks
Enter 3 to Add a task
Enter 4 to Exit

```

**Main Operations:**

1. **Show Due Tasks**  
   - Lists all pending tasks.  
   - Options:  
     - **1** → Mark a task as completed  
     - **2** → Delete a task  
     - **0** → Return to main menu  

2. **Show Completed Tasks**  
   - Displays all completed tasks.

3. **Add a Task**  
   - Lets you enter a new task.  
   - Type `0` to go back to the main menu.

4. **Exit**  
   - Closes the application.

---

## 📋 Example Usage

```

Enter 1 to show Due Tasks
Enter 2 to show Completed Tasks
Enter 3 to Add a task
Enter 4 to Exit

> 3
> Enter Task you want to add, 0 for main menu: Buy groceries
> \['Buy groceries']
> Enter Task you want to add, 0 for main menu: Call the doctor
> \['Buy groceries', 'Call the doctor']
> Enter Task you want to add, 0 for main menu: 0

```

---

## 🧠 Concepts Used

* **Python Lists** for storing tasks (`dueTasks`, `completedTasks`, `deletedTasks`)
* **Loops (`while True`)** for continuous menu interaction
* **`match-case` Statement** for cleaner menu control (Python 3.10+)
* **`enumerate()`** for numbering task lists
* **Error Handling (`try-except`)** for invalid inputs

---

## 📌 Requirements

* **Python 3.10+** (because of `match-case`)
* Works on **Windows / macOS / Linux** (Terminal or Command Prompt)

---


## 👨‍💻 Author

**Muhammad Hassan Raza**
🔗 [Linkedin Profile](https://www.linkedin.com/in/muhammad-hassan-raza-274805282/)

