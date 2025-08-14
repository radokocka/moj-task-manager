# 📝 Task Manager CLI

A simple yet powerful command-line task management application built with Python. Perfect for organizing your daily tasks right from your terminal!

## ✨ Features

- ➕ **Add Tasks** - Create new tasks with customizable priority levels
- 📋 **List Tasks** - View pending tasks or all tasks including completed ones
- ✅ **Complete Tasks** - Mark tasks as done with timestamps
- 🗑️ **Delete Tasks** - Remove tasks you no longer need
- 🔄 **Persistent Storage** - Your tasks are automatically saved to a JSON file
- 🎨 **Priority Colors** - Visual priority indicators (🔴 High, 🟡 Medium, 🟢 Low)
- 📅 **Timestamps** - Track when tasks were created and completed

## 🚀 Quick Start

### Prerequisites

- Python 3.6 or higher

### Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/radokocka/moj-prvy-projekt.git
   cd moj-prvy-projekt
   ```

2. Make the script executable (optional):
   ```bash
   chmod +x task_manager_cli.py
   ```

## 🛠️ Usage

### Add a new task
```bash
python3 task_manager_cli.py add "Complete homework"
python3 task_manager_cli.py add "Buy groceries" -p high
python3 task_manager_cli.py add "Call mom" -p low
```

### List tasks
```bash
# Show pending tasks only
python3 task_manager_cli.py list

# Show all tasks (including completed)
python3 task_manager_cli.py list --all
```

### Complete a task
```bash
python3 task_manager_cli.py complete 1
```

### Delete a task
```bash
python3 task_manager_cli.py delete 2
```

### Get help
```bash
python3 task_manager_cli.py --help
```

## 📖 Example Session

```bash
$ python3 task_manager_cli.py add "Learn Python" -p high
✅ Task added: [1] Learn Python

$ python3 task_manager_cli.py add "Read a book" -p medium
✅ Task added: [2] Read a book

$ python3 task_manager_cli.py add "Exercise" -p low
✅ Task added: [3] Exercise

$ python3 task_manager_cli.py list
=== Pending Tasks ===
○ [1] 🔴 Learn Python
○ [2] 🟡 Read a book
○ [3] 🟢 Exercise

$ python3 task_manager_cli.py complete 1
✅ Task completed: [1] Learn Python

$ python3 task_manager_cli.py list --all
=== All Tasks ===
✓ [1] 🔴 Learn Python
    Completed: 2025-08-14 12:22
○ [2] 🟡 Read a book
○ [3] 🟢 Exercise
```

## 🏗️ Project Structure

```
moj-prvy-projekt/
├── task_manager_cli.py    # Main application file
├── tasks.json             # Task data storage (created automatically)
└── README.md             # Project documentation
```

## 🎯 Priority Levels

- **🔴 High Priority** - Urgent tasks that need immediate attention
- **🟡 Medium Priority** - Important tasks with moderate urgency (default)
- **🟢 Low Priority** - Tasks that can be done when time permits

## 💾 Data Storage

Tasks are automatically saved to a `tasks.json` file in the same directory. This file contains:
- Task ID and description
- Completion status
- Creation timestamp
- Priority level
- Completion timestamp (when applicable)

## 🔮 Future Enhancements

- [ ] Due dates and reminders
- [ ] Task categories/tags
- [ ] Search and filter functionality
- [ ] Export tasks to different formats
- [ ] Task statistics and analytics
- [ ] Web interface

## 🤝 Contributing

This is a beginner-friendly project! Contributions, issues, and feature requests are welcome. Feel free to check the [issues page](../../issues).

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 👨‍💻 Author

**Radoslav Kocka** - [@radokocka](https://github.com/radokocka)

---

⭐ **Star this repo if you found it helpful!**

*This is my first GitHub project - a simple task manager CLI built while learning Python and Git. Any feedback or suggestions are greatly appreciated!*