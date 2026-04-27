from collections import deque

def round_robin(processes, quantum):
    queue = deque(processes)
    time = 0
    while queue:
        p = queue.popleft()
        if p["burst_time"] > quantum:
            time += quantum
            p["burst_time"] -= quantum
            queue.append(p)
        else:
            time += p["burst_time"]
            p["waiting_time"] = time - p["arrival_time"] - p["burst_time"]
            p["turnaround_time"] = time - p["arrival_time"]
    return processes