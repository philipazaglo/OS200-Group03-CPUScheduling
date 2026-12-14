def fcfs_schedule(processes):
    """
    First-Come, First-Served (non-preemptive) CPU scheduling.
    Each item in `processes` is a tuple: (pid, arrival_time, burst_time)
    """
    ordered = sorted(processes, key=lambda p: (p[1], p[0]))
    current_time = 0
    results = []

    for pid, arrival, burst in ordered:
        if current_time < arrival:
            current_time = arrival
        start_time = current_time
        completion_time = start_time + burst
        turnaround_time = completion_time - arrival
        waiting_time = start_time - arrival
        current_time = completion_time

        results.append({
            "pid": pid,
            "arrival": arrival,
            "burst": burst,
            "start": start_time,
            "completion": completion_time,
            "turnaround": turnaround_time,
            "waiting": waiting_time,
        })

    return results
