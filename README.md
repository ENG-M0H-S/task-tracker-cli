# Task Tracker CLI

A simple and efficient command-line task tracker built with Python to help you manage your daily tasks.

## 🌟 Features

- ✅ Add, update, and delete tasks
- ✅ Mark tasks as todo, in-progress, or done
- ✅ List tasks with filtering by status
- ✅ Persistent storage using JSON
- ✅ Beautiful table display with emojis
- ✅ Error handling and input validation

## 🚀 Quick Start

### Prerequisites
- Python 3.6 or higher

### Installation

1. Clone the repository:
```bash
git remote add origin https://github.com/ENG-M0H-S/task-tracker-cli.git
cd task-tracker-cli


https://roadmap.sh/projects/task-tracker

Usage
Adding a task

python task_tracker.py add "Buy groceries" "Fruits and vegetables"
python task_tracker.py add "Complete Python project"

Listing tasks

python task_tracker.py list          # All tasks
python task_tracker.py list todo     # Todo tasks only
python task_tracker.py list done     # Completed tasks
python task_tracker.py list progress # Tasks in progress


task-tracker-cli/
├── task_tracker.py    # Main application
├── tasks.json         # Data storage (auto-created)
└── README.md          # This file