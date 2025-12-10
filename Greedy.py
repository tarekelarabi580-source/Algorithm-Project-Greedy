# ----------------------------------------------------------
# Project: Greedy Algorithm - Shortest Processing Time (SPT)
# Student: Tarek Elarabi
# ----------------------------------------------------------

# Python Standard Libraries
import sys
import math
tasks = [
    ("T1", 6),
    ("T2", 2),
    ("T3", 8),
    ("T4", 3)
]

tasks_sorted = sorted(tasks, key=lambda x: x[1])

completion_times = []
current_time = 0

for task, time in tasks_sorted:
    current_time += time
    completion_times.append((task, time, current_time))

for t in completion_times:
    print(t)

total_completion = sum(t[2] for t in completion_times)
print("Total Completion Time =", total_completion)
