#!/usr/bin/env python3

import json
import os
import argparse
from datetime import datetime
from typing import List, Dict, Optional

class TaskManager:
    def __init__(self, data_file: str = "tasks.json"):
        self.data_file = data_file
        self.tasks = self.load_tasks()
    
    def load_tasks(self) -> List[Dict]:
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except (json.JSONDecodeError, FileNotFoundError):
                return []
        return []
    
    def save_tasks(self):
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump(self.tasks, f, ensure_ascii=False, indent=2)
    
    def add_task(self, description: str, priority: str = "medium") -> Dict:
        task = {
            "id": len(self.tasks) + 1,
            "description": description,
            "completed": False,
            "created_at": datetime.now().isoformat(),
            "priority": priority
        }
        self.tasks.append(task)
        self.save_tasks()
        return task
    
    def list_tasks(self, show_completed: bool = False) -> List[Dict]:
        if show_completed:
            return self.tasks
        return [task for task in self.tasks if not task["completed"]]
    
    def complete_task(self, task_id: int) -> Optional[Dict]:
        for task in self.tasks:
            if task["id"] == task_id:
                task["completed"] = True
                task["completed_at"] = datetime.now().isoformat()
                self.save_tasks()
                return task
        return None
    
    def delete_task(self, task_id: int) -> bool:
        for i, task in enumerate(self.tasks):
            if task["id"] == task_id:
                del self.tasks[i]
                self.save_tasks()
                return True
        return False
    
    def find_task(self, task_id: int) -> Optional[Dict]:
        for task in self.tasks:
            if task["id"] == task_id:
                return task
        return None

def print_tasks(tasks: List[Dict], title: str = "Tasks"):
    print(f"\n=== {title} ===")
    if not tasks:
        print("No tasks found.")
        return
    
    for task in tasks:
        status = "✓" if task["completed"] else "○"
        priority_symbols = {"high": "🔴", "medium": "🟡", "low": "🟢"}
        priority_symbol = priority_symbols.get(task["priority"], "⚪")
        
        print(f"{status} [{task['id']}] {priority_symbol} {task['description']}")
        if task["completed"]:
            completed_date = datetime.fromisoformat(task["completed_at"]).strftime("%Y-%m-%d %H:%M")
            print(f"    Completed: {completed_date}")

def main():
    parser = argparse.ArgumentParser(description="Simple Task Manager CLI")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    # Add task command
    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("description", help="Task description")
    add_parser.add_argument("-p", "--priority", choices=["low", "medium", "high"], 
                          default="medium", help="Task priority")
    
    # List tasks command
    list_parser = subparsers.add_parser("list", help="List tasks")
    list_parser.add_argument("-a", "--all", action="store_true", 
                           help="Show completed tasks too")
    
    # Complete task command
    complete_parser = subparsers.add_parser("complete", help="Mark task as completed")
    complete_parser.add_argument("id", type=int, help="Task ID to complete")
    
    # Delete task command
    delete_parser = subparsers.add_parser("delete", help="Delete a task")
    delete_parser.add_argument("id", type=int, help="Task ID to delete")
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    manager = TaskManager()
    
    if args.command == "add":
        task = manager.add_task(args.description, args.priority)
        print(f"✅ Task added: [{task['id']}] {task['description']}")
    
    elif args.command == "list":
        tasks = manager.list_tasks(show_completed=args.all)
        title = "All Tasks" if args.all else "Pending Tasks"
        print_tasks(tasks, title)
    
    elif args.command == "complete":
        task = manager.complete_task(args.id)
        if task:
            print(f"✅ Task completed: [{task['id']}] {task['description']}")
        else:
            print(f"❌ Task with ID {args.id} not found")
    
    elif args.command == "delete":
        if manager.delete_task(args.id):
            print(f"🗑️  Task {args.id} deleted")
        else:
            print(f"❌ Task with ID {args.id} not found")

if __name__ == "__main__":
    main()