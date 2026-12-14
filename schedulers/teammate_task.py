def priority_schedule(processes):
    """
    Priority (non-preemptive) CPU scheduling.
    Lower priority number = higher priority.
    Each item in `processes` is a tuple: (pid, arrival_time, burst_time, priority)
    """
    remaining = list(processes)
    current_time = 0
    results = []

    while remaining:
        available = [p for p in remaining if p[1] <= current_time]
        if not available:
            current_time = min(p[1] for p in remaining)
            continue

        chosen = min(available, key=lambda p: (p[3], p[1], p[0]))
        remaining.remove(chosen)

        pid, arrival, burst, priority = chosen
        start_time = current_time
        completion_time = start_time + burst
        turnaround_time = completion_time - arrival
        waiting_time = start_time - arrival
        current_time = completion_time

        results.append({
            "pid": pid,
            "arrival": arrival,
            "burst": burst,
            "priority": priority,
            "start": start_time,
            "completion": completion_time,
            "turnaround": turnaround_time,
            "waiting": waiting_time,
        })

    return results
