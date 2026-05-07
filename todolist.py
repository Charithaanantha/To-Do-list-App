import json
import os
from datetime import datetime
DATA_FILE = "tasks.json"
def load_tasks():
    if not os.path.exists(DATA_FILE):
        return []
    
    try:
        with open(DATA_FILE, 'r') as file:
            return json.load(file)
    except json.JSONDecodeError:
        print("Error: Data file is corrupted. Starting with empty list.")
        return []
    except Exception as e:
        print(f"Error loading file: {e}")
        return []

def save_tasks(tasks):
    try:
        with open(DATA_FILE, 'w') as file:
            json.dump(tasks, file, indent=4)
        return True
    except Exception as e:
        print(f"Error saving data: {e}")
        return False

def display_menu():
    print("\n" + "="*60)
    print("TO-DO LIST APP")
    print("="*60)
    print("1. Add Task")
    print("2. View All Tasks")
    print("3. View Tasks by Status")
    print("4. Mark Task as Complete")
    print("5. Delete Task")
    print("6. Edit Task")
    print("7. Search Tasks")
    print("8. Statistics")
    print("9. Exit")
    print("="*60)

def get_next_id(tasks):
    if not tasks:
        return 1
    return max(task['id'] for task in tasks) + 1

def add_task(tasks):
    print("\n--- Add New Task ---")
    title = input("Task Title: ").strip()
    if not title:
        print("Task title cannot be empty!")
        return tasks
    description = input("Description (optional): ").strip()
    if not description:
        description = "No description"
    print("\nPriority Levels:")
    print("1. High 🔴")
    print("2. Medium 🟡")
    print("3. Low 🟢")
    priority_choice = input("Select priority (1-3) [Default: 2]: ").strip()
    
    priority_map = {'1': 'High', '2': 'Medium', '3': 'Low'}
    priority = priority_map.get(priority_choice, 'Medium')
    due_date = input("Due Date (YYYY-MM-DD) or press Enter to skip: ").strip()
    if due_date:
        try:
            datetime.strptime(due_date, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format! Setting no due date.")
            due_date = "No due date"
    else:
        due_date = "No due date"
    task = {
        'id': get_next_id(tasks),
        'title': title,
        'description': description,
        'status': 'Pending',
        'priority': priority,
        'due_date': due_date,
        'created_at': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        'completed_at': None
    }
    
    tasks.append(task)
    
    if save_tasks(tasks):
        print(f"\nTask added successfully! (ID: {task['id']})")
        print(f"Title: {title}")
        print(f"Priority: {priority}")
    else:
        print("Failed to save task!")
    
    return tasks

def view_all_tasks(tasks):
    print("\n--- All Tasks ---")
    
    if not tasks:
        print("📭 No tasks found. Your to-do list is empty!")
        return
    priority_order = {'High': 0, 'Medium': 1, 'Low': 2}
    status_order = {'Pending': 0, 'Completed': 1}
    sorted_tasks = sorted(tasks, key=lambda x: (status_order[x['status']], priority_order[x['priority']]))
    
    print("\n" + "-"*110)
    print(f"{'ID':<4} {'Status':<10} {'Priority':<8} {'Title':<25} {'Due Date':<12} {'Created':<20}")
    print("-"*110)
    
    for task in sorted_tasks:
        status_icon = "✅" if task['status'] == 'Completed' else "⏳"
        priority_icon = "🔴" if task['priority'] == 'High' else "🟡" if task['priority'] == 'Medium' else "🟢"
        
        print(f"{task['id']:<4} {status_icon} {task['status']:<7} {priority_icon} {task['priority']:<6} "
              f"{task['title'][:24]:<25} {task['due_date'][:11]:<12} {task['created_at'][:19]:<20}")
    
    print("-"*110)
    pending = sum(1 for t in tasks if t['status'] == 'Pending')
    completed = sum(1 for t in tasks if t['status'] == 'Completed')
    print(f"\nSummary: {pending} pending | {completed} completed | Total: {len(tasks)} tasks")

def view_by_status(tasks):
    print("\n--- View Tasks by Status ---")
    
    if not tasks:
        print("No tasks found.")
        return
    
    print("\n1. Pending Tasks")
    print("2. Completed Tasks")
    print("3. All Tasks")
    
    choice = input("\nSelect option (1-3): ").strip()
    
    if choice == '1':
        filtered = [t for t in tasks if t['status'] == 'Pending']
        status_filter = "Pending"
    elif choice == '2':
        filtered = [t for t in tasks if t['status'] == 'Completed']
        status_filter = "Completed"
    elif choice == '3':
        filtered = tasks
        status_filter = "All"
    else:
        print("Invalid choice!")
        return
    
    if not filtered:
        print(f"\nNo {status_filter.lower()} tasks found.")
        return
    
    print(f"\n--- {status_filter} Tasks ---")
    print("-"*100)
    print(f"{'ID':<4} {'Title':<30} {'Priority':<10} {'Due Date':<12} {'Description':<40}")
    print("-"*100)
    
    for task in filtered:
        print(f"{task['id']:<4} {task['title'][:29]:<30} {task['priority']:<10} "
              f"{task['due_date'][:11]:<12} {task['description'][:39]:<40}")
    
    print("-"*100)

def mark_complete(tasks):
    print("\n--- Mark Task as Complete ---")
    
    if not tasks:
        print("No tasks to mark as complete.")
        return tasks
    pending_tasks = [t for t in tasks if t['status'] == 'Pending']
    
    if not pending_tasks:
        print("All tasks are already completed! Great job!")
        return tasks
    
    print("\nPending Tasks:")
    for task in pending_tasks:
        print(f"[{task['id']}] {task['title']} (Priority: {task['priority']})")
    
    try:
        task_id = int(input("\nEnter Task ID to mark as complete: ").strip())
        
        for task in tasks:
            if task['id'] == task_id:
                if task['status'] == 'Completed':
                    print(f"Task '{task['title']}' is already completed!")
                    return tasks
                
                task['status'] = 'Completed'
                task['completed_at'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                
                if save_tasks(tasks):
                    print(f"\nTask '{task['title']}' marked as complete!")
                    print(f"Completed at: {task['completed_at']}")
                else:
                    print("Failed to update task!")
                return tasks
        
        print(f"Task with ID {task_id} not found!")
        
    except ValueError:
        print("Invalid ID! Please enter a number.")
    
    return tasks

def delete_task(tasks):
    print("\n--- Delete Task ---")
    
    if not tasks:
        print("No tasks to delete.")
        return tasks
    
    view_all_tasks(tasks)
    
    try:
        task_id = int(input("\nEnter Task ID to delete: ").strip())
        task_to_delete = None
        for task in tasks:
            if task['id'] == task_id:
                task_to_delete = task
                break
        
        if task_to_delete:
            print(f"\nTask: {task_to_delete['title']}")
            print(f"Status: {task_to_delete['status']}")
            confirm = input("\nAre you sure you want to delete this task? (y/n): ").strip().lower()
            
            if confirm == 'y':
                tasks = [t for t in tasks if t['id'] != task_id]
                for i, task in enumerate(tasks, 1):
                    task['id'] = i
                
                if save_tasks(tasks):
                    print(f"Task '{task_to_delete['title']}' deleted successfully!")
                else:
                    print("Failed to delete task!")
            else:
                print("Deletion cancelled.")
        else:
            print(f"Task with ID {task_id} not found!")
            
    except ValueError:
        print("Invalid ID! Please enter a number.")
    
    return tasks

def edit_task(tasks):
    print("\n--- Edit Task ---")
    
    if not tasks:
        print("📭 No tasks to edit.")
        return tasks
    
    view_all_tasks(tasks)
    
    try:
        task_id = int(input("\nEnter Task ID to edit: ").strip())
        
        for task in tasks:
            if task['id'] == task_id:
                print(f"\nEditing Task: {task['title']}")
                print("(Press Enter to keep current value)\n")
                new_title = input(f"Title [{task['title']}]: ").strip()
                if new_title:
                    task['title'] = new_title
                new_description = input(f"Description [{task['description']}]: ").strip()
                if new_description:
                    task['description'] = new_description
                print(f"\nCurrent Priority: {task['priority']}")
                print("1. High")
                print("2. Medium")
                print("3. Low")
                priority_choice = input("Select new priority (1-3) or Enter to skip: ").strip()
                
                priority_map = {'1': 'High', '2': 'Medium', '3': 'Low'}
                if priority_choice in priority_map:
                    task['priority'] = priority_map[priority_choice]
                new_due_date = input(f"Due Date [{task['due_date']}]: ").strip()
                if new_due_date and new_due_date.lower() != 'no due date':
                    try:
                        datetime.strptime(new_due_date, "%Y-%m-%d")
                        task['due_date'] = new_due_date
                    except ValueError:
                        print("Invalid date format! Keeping old due date.")
                
                if save_tasks(tasks):
                    print(f"\nTask updated successfully!")
                else:
                    print("Failed to update task!")
                return tasks
        
        print(f"Task with ID {task_id} not found!")
        
    except ValueError:
        print("Invalid ID! Please enter a number.")
    
    return tasks

def search_tasks(tasks):
    print("\n--- Search Tasks ---")
    
    if not tasks:
        print("No tasks to search.")
        return
    keyword = input("Enter search keyword: ").strip().lower()
    if not keyword:
        print("Please enter a search keyword!")
        return
    results = []
    for task in tasks:
        if (keyword in task['title'].lower() or 
            keyword in task['description'].lower() or
            keyword in task['priority'].lower()):
            results.append(task)
    
    if not results:
        print(f"\nNo tasks found matching '{keyword}'")
        return
    
    print(f"\nSearch Results for '{keyword}':")
    print("-"*100)
    print(f"{'ID':<4} {'Status':<10} {'Title':<30} {'Priority':<10} {'Due Date':<12}")
    print("-"*100)
    
    for task in results:
        status_icon = "✅" if task['status'] == 'Completed' else "⏳"
        print(f"{task['id']:<4} {status_icon} {task['status']:<7} {task['title'][:29]:<30} "
              f"{task['priority']:<10} {task['due_date'][:11]:<12}")
    
    print("-"*100)
    print(f"Found {len(results)} matching task(s)")

def show_statistics(tasks):
    print("\n--- Task Statistics ---")
    
    if not tasks:
        print("No tasks to analyze.")
        return    
    total = len(tasks)
    pending = sum(1 for t in tasks if t['status'] == 'Pending')
    completed = sum(1 for t in tasks if t['status'] == 'Completed')
    high_priority = sum(1 for t in tasks if t['priority'] == 'High')
    medium_priority = sum(1 for t in tasks if t['priority'] == 'Medium')
    low_priority = sum(1 for t in tasks if t['priority'] == 'Low')
    completion_rate = (completed / total) * 100 if total > 0 else 0
    today = datetime.now().date()
    overdue = 0
    for task in tasks:
        if task['status'] == 'Pending' and task['due_date'] != 'No due date':
            try:
                due_date = datetime.strptime(task['due_date'], "%Y-%m-%d").date()
                if due_date < today:
                    overdue += 1
            except:
                pass
    
    print("\n" + "="*50)
    print("OVERALL STATISTICS")
    print("="*50)
    print(f"Total Tasks: {total}")
    print(f"Pending Tasks: {pending}")
    print(f"Completed Tasks: {completed}")
    print(f"Completion Rate: {completion_rate:.1f}%")
    
    print("\n" + "="*50)
    print("PRIORITY BREAKDOWN")
    print("="*50)
    print(f"High Priority: {high_priority} tasks")
    print(f"Medium Priority: {medium_priority} tasks")
    print(f"Low Priority: {low_priority} tasks")
    if overdue > 0:
        print(f"\nOverdue Tasks: {overdue}")
        print("(Pending tasks past their due date)")
    print("\n" + "="*50)
    print("PRODUCTIVITY INSIGHTS")
    print("="*50)
    
    if completion_rate == 100:
        print("Excellent! You've completed all tasks!")
    elif completion_rate >= 70:
        print("Great progress! Keep up the momentum!")
    elif completion_rate >= 50:
        print("Good progress! A bit more to go!")
    elif completion_rate >= 30:
        print("Keep pushing! You're making progress!")
    else:
        print("Start with small tasks to build momentum!")
    
    if high_priority > 0 and pending > 0:
        high_pending = sum(1 for t in tasks if t['priority'] == 'High' and t['status'] == 'Pending')
        if high_pending > 0:
            print(f"You have {high_pending} high-priority pending tasks!")

def main():
    print("\nWelcome to To-Do List App!")
    tasks = load_tasks()
    print(f"Loaded {len(tasks)} task(s) from {DATA_FILE}")
    
    while True:
        display_menu()
        choice = input("\nEnter your choice (1-9): ").strip()     
        if choice == '1':
            tasks = add_task(tasks)
        elif choice == '2':
            view_all_tasks(tasks)
        elif choice == '3':
            view_by_status(tasks)
        elif choice == '4':
            tasks = mark_complete(tasks)
        elif choice == '5':
            tasks = delete_task(tasks)
        elif choice == '6':
            tasks = edit_task(tasks)
        elif choice == '7':
            search_tasks(tasks)
        elif choice == '8':
            show_statistics(tasks)
        elif choice == '9':
            print("\nThank you for using To-Do List App!")
            print(f"Your tasks are saved in '{DATA_FILE}'")
            print("Goodbye! Stay productive!")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 9.")
        
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
