def sjf_schedule(processes):
    """
    Shortest Job First (non-preemptive) CPU scheduling.
    Each item in `processes` is a tuple: (pid, arrival_time, burst_time)
    """
    remaining = list(processes)
    current_time = 0
    results = []

    while remaining:
        available = [p for p in remaining if p[1] <= current_time]
        if not available:
            current_time = min(p[1] for p in remaining)
            continue

        chosen = min(available, key=lambda p: (p[2], p[1], p[0]))
        remaining.remove(chosen)

        pid, arrival, burst = chosen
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
