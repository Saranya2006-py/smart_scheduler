from ml.model import predict_best
from scheduler.fcfs import fcfs
from scheduler.sjf import sjf
from scheduler.priority import priority_scheduling

def smart_schedule(processes):
    algo = predict_best(processes)

    if algo == 0:
        return fcfs(processes), "FCFS"
    elif algo == 1:
        return sjf(processes), "SJF"
    else:
        return priority_scheduling(processes), "Priority"