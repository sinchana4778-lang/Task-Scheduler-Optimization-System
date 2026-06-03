import heapq
import pandas as pd

class Task:
    def __init__(self, name, priority, deadline, execution_time, profit):
        self.name = name
        self.priority = priority
        self.deadline = deadline
        self.execution_time = execution_time
        self.profit = profit

    def __repr__(self):
        return f"{self.name}"


tasks = [
    Task("Backend API", 5, 2, 1, 100),
    Task("UI Design", 4, 4, 2, 80),
    Task("Testing", 3, 3, 2, 60),
    Task("Database", 5, 1, 1, 120),
    Task("Deployment", 2, 5, 1, 40),
    Task("Documentation", 1, 6, 2, 20)
]


valid_tasks = []

for task in tasks:
    if task.deadline > 0 and task.execution_time > 0:
        valid_tasks.append(task)

sorted_tasks = sorted(valid_tasks, key=lambda x: x.deadline)

heap = []

current_time = 0

for task in sorted_tasks:

    current_time += task.execution_time

    heapq.heappush(heap, (task.profit, task))

    if current_time > task.deadline:

        removed_profit, removed_task = heapq.heappop(heap)

        current_time -= removed_task.execution_time


selected_tasks = []

total_profit = 0

for profit, task in heap:
    selected_tasks.append(task)
    total_profit += profit

selected_tasks.sort(key=lambda x: x.deadline)

print("\nOPTIMIZED SCHEDULE\n")

timeline = 0

completed = []

for task in selected_tasks:

    start = timeline
    end = timeline + task.execution_time

    timeline = end

    completed.append([
        task.name,
        start,
        end,
        task.deadline,
        task.profit
    ])

    print(
        f"{task.name} | Start:{start} End:{end} Deadline:{task.deadline}"
    )


completed_names = [t.name for t in selected_tasks]

missed_tasks = []

for task in tasks:
    if task.name not in completed_names:
        missed_tasks.append(task.name)

print("\nMISSED TASKS")
for task in missed_tasks:
    print(task)

print("\nTOTAL PROFIT:", total_profit)

df = pd.DataFrame(
    completed,
    columns=[
        "Task",
        "Start",
        "End",
        "Deadline",
        "Profit"
    ]
)

df.to_csv(
    "outputs/schedule_report.csv",
    index=False
)

with open(
    "outputs/schedule_report.txt",
    "w"
) as file:

    file.write("TASK SCHEDULER REPORT\n\n")

    for row in completed:
        file.write(str(row) + "\n")

    file.write(
        f"\nTotal Profit: {total_profit}\n"
    )

    file.write(
        f"Missed Tasks: {missed_tasks}\n"
    )

print("\nReports Generated Successfully")