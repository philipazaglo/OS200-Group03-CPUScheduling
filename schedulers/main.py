from src.loader import load_processes
from src.metrics import calculate_metrics, print_comparison_table, print_schedule_table
from src.mod1_fcfs_sjf import run_fcfs, run_sjf, run_srtf
from src.mod2_rr_priority import run_priority_aging, run_rr
from src.mod3_mlfq import run_mlfq
from src.visualizer import render_gantt


def main(dataset_path="data/test_normal.json", quantum=2, aging_step=1, ctx_cost=0):
    processes = load_processes(dataset_path)
    summary = []

    configs = [
        ("FCFS", run_fcfs(processes)),
        ("SJF (Non-Preemptive)", run_sjf(processes)),
        ("SRTF (Preemptive)", run_srtf(processes)),
        (f"Round Robin (q={quantum})", run_rr(processes, quantum=quantum)),
        (f"Priority + Aging (step={aging_step})", run_priority_aging(processes, aging_step=aging_step)),
        (f"MLFQ (q=2,4,8; cs={ctx_cost})", run_mlfq(processes, quanta=(2, 4, 8), context_switch_cost=ctx_cost)),
    ]

    for label, (raw_rows, trace, ctx_switches) in configs:
        rows, avg_tat, avg_wt = calculate_metrics(raw_rows)
        print_schedule_table(label, rows, avg_tat, avg_wt, trace=trace)
        render_gantt(label, rows)
        summary.append({
            "algorithm": label,
            "avg_wt": avg_wt,
            "avg_tat": avg_tat,
            "context_switches": ctx_switches,
        })

    print_comparison_table(summary)


if __name__ == "__main__":
    main()
