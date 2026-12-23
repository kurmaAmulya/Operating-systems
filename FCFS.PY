# FCFS CPU Scheduling Algorithm

processes = [
    ["P1", 0, 5, 2],
    ["P2", 1, 3, 3],
    ["P3", 2, 8, 1],
    ["P4", 3, 6, 4]
]

# Sort processes according to Arrival Time
processes.sort(key=lambda x: x[1])

current_time = 0
total_wt = 0
total_tat = 0

print("PID\tAT\tBT\tWT\tTAT")

for p in processes:
    pid = p[0]
    at = p[1]
    bt = p[2]

    # Calculate Completion Time
    if current_time < at:
        current_time = at

    ct = current_time + bt

    # Calculate Waiting Time
    wt = current_time - at

    # Calculate Turnaround Time
    tat = ct - at

    total_wt += wt
    total_tat += tat

    print(pid, "\t", at, "\t", bt, "\t", wt, "\t", tat)

    current_time = ct

# Calculate averages
n = len(processes)

print("\nAverage Waiting Time =", total_wt / n)
print("Average Turnaround Time =", total_tat / n)