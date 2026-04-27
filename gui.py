import tkinter as tk
from tkinter import ttk, messagebox

from scheduler.fcfs import fcfs
from scheduler.sjf import sjf
from scheduler.priority import priority_scheduling
from scheduler.round_robin import round_robin
from scheduler.smart_scheduler import smart_schedule
from db.database import init_db, save_run
from utils.metrics import calculate_metrics

init_db()

processes = []

def add_process():
    try:
        pid = len(processes)
        at = int(arrival_entry.get())
        bt = int(burst_entry.get())
        pr = int(priority_entry.get())

        processes.append({
            "pid": pid,
            "arrival_time": at,
            "burst_time": bt,
            "priority": pr
        })

        process_list.insert(tk.END, f"P{pid} | AT:{at} BT:{bt} PR:{pr}")

        arrival_entry.delete(0, tk.END)
        burst_entry.delete(0, tk.END)
        priority_entry.delete(0, tk.END)

    except ValueError:
        messagebox.showerror("Error", "Please enter valid integers")


def run_scheduler():
    if not processes:
        messagebox.showerror("Error", "Add processes first")
        return

    selected = algo_combo.get()

    temp_processes = [p.copy() for p in processes]

    if selected == "FCFS":
        result = fcfs(temp_processes)
        algo = "FCFS"

    elif selected == "SJF":
        result = sjf(temp_processes)
        algo = "SJF"

    elif selected == "Priority":
        result = priority_scheduling(temp_processes)
        algo = "Priority"

    elif selected == "Round Robin":
        try:
            quantum = int(quantum_entry.get())
        except ValueError:
            messagebox.showerror("Error", "Enter valid Time Quantum")
            return
        result = round_robin(temp_processes, quantum)
        algo = "Round Robin"

    else:
        result, algo = smart_schedule(temp_processes)

    metrics = calculate_metrics(result)
    save_run(algo, metrics)

    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, f"Algorithm Used: {algo}\n")
    output_text.insert(tk.END, f"Average Waiting Time: {metrics['avg_waiting']:.2f}\n")
    output_text.insert(tk.END, f"Average Turnaround Time: {metrics['avg_turnaround']:.2f}\n")


# ---------------- UI DESIGN ---------------- #

root = tk.Tk()
root.title("Smart Process Scheduling System")
root.geometry("700x600")

title = tk.Label(root, text="Smart Process Scheduling System", font=("Arial", 16))
title.pack(pady=10)

frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(frame, text="Arrival Time").grid(row=0, column=0)
arrival_entry = tk.Entry(frame)
arrival_entry.grid(row=0, column=1)

tk.Label(frame, text="Burst Time").grid(row=1, column=0)
burst_entry = tk.Entry(frame)
burst_entry.grid(row=1, column=1)

tk.Label(frame, text="Priority").grid(row=2, column=0)
priority_entry = tk.Entry(frame)
priority_entry.grid(row=2, column=1)

tk.Button(frame, text="Add Process", command=add_process).grid(row=3, columnspan=2, pady=5)

process_list = tk.Listbox(root, width=60)
process_list.pack(pady=10)

algo_combo = ttk.Combobox(root, values=[
    "FCFS", "SJF", "Priority", "Round Robin", "Smart ML Scheduler"
])
algo_combo.current(0)
algo_combo.pack(pady=5)

tk.Label(root, text="Time Quantum (For RR)").pack()
quantum_entry = tk.Entry(root)
quantum_entry.pack()

tk.Button(root, text="Run Scheduler", command=run_scheduler).pack(pady=10)

output_text = tk.Text(root, height=10, width=70)
output_text.pack(pady=10)

root.mainloop()