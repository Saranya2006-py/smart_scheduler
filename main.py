from scheduler.fcfs import fcfs
from scheduler.sjf import sjf
from scheduler.priority import priority_scheduling
from scheduler.round_robin import round_robin
from scheduler.smart_scheduler import smart_schedule
from db.database import init_db, save_run
from utils.metrics import calculate_metrics

def get_processes():
    n = int(input("Enter number of processes: "))
    processes = []
    for i in range(n):
        at = int(input(f"P{i} Arrival Time: "))
        bt = int(input(f"P{i} Burst Time: "))
        pr = int(input(f"P{i} Priority: "))
        processes.append({
            "pid": i,
            "arrival_time": at,
            "burst_time": bt,
            "priority": pr
        })
    return processes

def main():
    init_db()
    processes = get_processes()

    print("\n1.FCFS 2.SJF 3.Priority 4.Round Robin 5.Smart ML Scheduler")
    choice = int(input("Choose Algorithm: "))

    if choice == 1:
        result = fcfs(processes)
        algo = "FCFS"
    elif choice == 2:
        result = sjf(processes)
        algo = "SJF"
    elif choice == 3:
        result = priority_scheduling(processes)
        algo = "Priority"
    elif choice == 4:
        quantum = int(input("Enter Time Quantum: "))
        result = round_robin(processes, quantum)
        algo = "Round Robin"
    else:
        result, algo = smart_schedule(processes)

    metrics = calculate_metrics(result)
    save_run(algo, metrics)

    print("\n--- Result ---")
    print("Algorithm Used:", algo)
    print("Average Waiting Time:", metrics["avg_waiting"])
    print("Average Turnaround Time:", metrics["avg_turnaround"])

if __name__ == "__main__":
    main()