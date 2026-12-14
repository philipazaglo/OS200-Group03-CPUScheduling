def calculate_metrics(rows):
    """
    Adds turnaround and waiting times to each row and returns averages.
    Each row expects 'arrival', 'burst', and 'completion'.
    """
    enriched = []
    for r in rows:
        row = dict(r)
        turnaround = row["completion"] - row["arrival"]
        waiting = turnaround - row["burst"]
        row["turnaround"] = turnaround
        row["waiting"] = waiting
        enriched.append(row)

    avg_tat = sum(r["turnaround"] for r in enriched) / len(enriched)
    avg_wt = sum(r["waiting"] for r in enriched) / len(enriched)
    return enriched, round(avg_tat, 2), round(avg_wt, 2)


def print_schedule_table(title, rows, avg_tat, avg_wt, trace=None):
    print(f"\n=== {title} ===")
    print(f"{'PID':<6}{'Arr':<6}{'Burst':<7}{'Start':<7}{'Comp':<7}{'TAT':<7}{'WT':<6}")
    for r in rows:
        print(
            f"{r['pid']:<6}{r['arrival']:<6}{r['burst']:<7}"
            f"{r['start']:<7}{r['completion']:<7}{r['turnaround']:<7}{r['waiting']:<6}"
        )
    print(f"Average Turnaround Time: {avg_tat:.2f} | Average Waiting Time: {avg_wt:.2f}")
    if trace:
        print("Step-by-step trace:")
        for line in trace:
            print(f"  - {line}")


def print_comparison_table(summary_rows):
    """
    summary_rows: list of dicts with keys 'algorithm', 'avg_wt', 'avg_tat', 'context_switches'
    """
    print("\n=== Algorithm Comparison Table ===")
    print(f"{'Algorithm':<32}{'Avg WT':<10}{'Avg TAT':<10}{'Ctx Switches':<14}")
    for item in summary_rows:
        print(
            f"{item['algorithm']:<32}"
            f"{item['avg_wt']:<10.2f}"
            f"{item['avg_tat']:<10.2f}"
            f"{item.get('context_switches', 0):<14}"
        )
