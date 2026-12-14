from schedulers.fcfs import fcfs_schedule
from schedulers.rr import rr_schedule
from schedulers.sjf import sjf_schedule
from schedulers.teammate_task import priority_schedule


def print_table(title, rows):
    print(f"\n=== {title} ===")
    print(f"{'PID':<6}{'Arr':<6}{'Burst':<7}{'Start':<7}{'Comp':<7}{'TAT':<7}{'WT':<6}")
    for r in rows:
        print(
            f"{r['pid']:<6}{r['arrival']:<6}{r['burst']:<7}"
            f"{r['start']:<7}{r['completion']:<7}{r['turnaround']:<7}{r['waiting']:<6}"
        )
    avg_tat = sum(r["turnaround"] for r in rows) / len(rows)
    avg_wt = sum(r["waiting"] for r in rows) / len(rows)
    print(f"Average Turnaround Time: {avg_tat:.2f} | Average Waiting Time: {avg_wt:.2f}")


def main():
    base_processes = [
        ("P1", 0, 5),
        ("P2", 1, 3),
        ("P3", 2, 8),
        ("P4", 3, 6),
    ]

    priority_processes = [
        ("P1", 0, 5, 2),
        ("P2", 1, 3, 1),
        ("P3", 2, 8, 4),
        ("P4", 3, 6, 3),
    ]

    print_table("FCFS Scheduling", fcfs_schedule(base_processes))
    print_table("SJF Scheduling (Non-Preemptive)", sjf_schedule(base_processes))
    print_table("Round Robin Scheduling (Quantum = 2)", rr_schedule(base_processes, quantum=2))
    print_table("Priority Scheduling (Non-Preemptive)", priority_schedule(priority_processes))


if __name__ == "__main__":
    main()
