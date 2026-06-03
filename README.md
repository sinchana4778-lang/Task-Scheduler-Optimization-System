# Task Scheduler Optimization System

## Overview

The Task Scheduler Optimization System is a Data Structures and Algorithms (DSA) project that optimizes task execution order using Greedy Algorithms and Priority Queues (Heaps).

The system schedules tasks based on deadlines, execution time, priority, and profit score to maximize overall profit while minimizing missed deadlines.

This project demonstrates real-world scheduling concepts used in operating systems, cloud computing, project management platforms, and resource allocation systems.

---

## Problem Statement

Organizations often have multiple tasks competing for limited execution time and resources.

Without proper scheduling:

* Deadlines may be missed
* Resources may be underutilized
* High-value tasks may be delayed
* Overall productivity decreases

This project solves the problem by generating an optimized schedule that selects the most valuable tasks while respecting scheduling constraints.

---

## Features

* Task creation and management
* Task validation
* Deadline-based sorting
* Heap-based Priority Queue implementation
* Greedy scheduling optimization
* Missed task detection
* Execution timeline generation
* Profit calculation
* CSV report generation
* TXT report generation
* Command-line interface

---

## DSA Concepts Used

### Data Structures

* Arrays / Lists
* Priority Queue
* Heap

### Algorithms

* Greedy Algorithm
* Sorting
* Scheduling Optimization

### Complexity

* Sorting: O(n log n)
* Heap Operations: O(log n)
* Total Scheduling Complexity: O(n log n)

---

## Project Workflow

Task Input
↓
Validation
↓
Deadline Sorting
↓
Priority Queue (Heap)
↓
Greedy Scheduling
↓
Optimized Task Selection
↓
Timeline Generation
↓
Performance Analysis
↓
Report Generation

---

## Project Structure

Task-Scheduler-Optimization-System/

├── data/
│ └── tasks.csv

├── src/
│ ├── task.py
│ ├── scheduler.py
│ └── report.py

├── outputs/
│ ├── schedule_report.csv
│ └── schedule_report.txt

├── images/

├── docs/

├── README.md

├── requirements.txt

├── .gitignore

└── main.py

---

## Installation

### Clone Repository

git clone <repository-url>

cd Task-Scheduler-Optimization-System

### Create Virtual Environment

Windows

python -m venv venv

venv\Scripts\activate

Mac/Linux

python3 -m venv venv

source venv/bin/activate

### Install Dependencies

pip install -r requirements.txt

---

## Requirements

pandas

---

## Run Project

python main.py

---

## Sample Output

OPTIMIZED SCHEDULE

Database | Start:0 End:1 Deadline:1

Backend API | Start:1 End:2 Deadline:2

UI Design | Start:2 End:4 Deadline:4

Deployment | Start:4 End:5 Deadline:5

MISSED TASKS

Testing

Documentation

TOTAL PROFIT: 340

Reports Generated Successfully

---

## Generated Reports

The system automatically generates:

* outputs/schedule_report.csv
* outputs/schedule_report.txt

These reports contain:

* Scheduled Tasks
* Execution Timeline
* Deadlines
* Profit Values
* Missed Tasks
* Total Profit

---

## Screenshots

Add screenshots inside the images folder:

* Project Folder Structure
* Terminal Execution
* Optimized Schedule Output
* Missed Tasks Output
* CSV Report
* TXT Report
* GitHub Repository Preview

---

## Real-World Applications

* Operating System Process Scheduling
* Cloud Resource Scheduling
* Project Management Systems
* Manufacturing Planning
* Workflow Automation
* Logistics Optimization

---

## Learning Outcomes

Through this project I learned:

* Greedy Scheduling Techniques
* Heap and Priority Queue Implementation
* Optimization Problem Solving
* Algorithm Complexity Analysis
* Report Generation
* GitHub Project Management
* Real-world Scheduling Systems

---

## Future Improvements

* GUI Dashboard
* Multiple Resource Scheduling
* Employee Skill Matching
* OR-Tools Optimization Solver
* Interactive Task Input
* Web-Based Scheduling Interface

---

## Author

Sinchana Gowda

Built as a DSA and Optimization Project for learning scheduling algorithms, heaps, greedy strategies, and real-world optimization systems.
