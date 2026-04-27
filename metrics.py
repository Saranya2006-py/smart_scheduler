def calculate_metrics(processes):
    total_wt = sum(p.get("waiting_time", 0) for p in processes)
    total_tat = sum(p.get("turnaround_time", 0) for p in processes)
    n = len(processes)

    return {
        "avg_waiting": total_wt / n,
        "avg_turnaround": total_tat / n
    }