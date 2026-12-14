from collections import deque


def rr_schedule(processes, quantum=2):
    """
    Round Robin CPU scheduling with a fixed time quantum.
    Each item in `processes` is a tuple: (pid, arrival_time, burst_time)
    """
    if quantum <= 0:
        raise ValueError("quantum must be greater than 0")

    ordered = sorted(processes, key=lambda p: (p[1], p[0]))
    n = len(ordered)
    idx = 0
    current_time = 0
    ready = deque()
    remaining_burst = {p[0]: p[2] for p in ordered}
    first_start = {}
    completion_map = {}

    while idx < n or ready:
        if not ready and idx < n and current_time < ordered[idx][1]:
            current_time = ordered[idx][1]

        while idx < n and ordered[idx][1] <= current_time:
            ready.append(ordered[idx][0])
            idx += 1

        pid = ready.popleft()
        if pid not in first_start:
            first_start[pid] = current_time

        run_time = min(quantum, remaining_burst[pid])
        current_time += run_time
        remaining_burst[pid] -= run_time

        while idx < n and ordered[idx][1] <= current_time:
            ready.append(ordered[idx][0])
            idx += 1

        if remaining_burst[pid] > 0:
            ready.append(pid)
        else:
            completion_map[pid] = current_time

    results = []
    for pid, arrival, burst in ordered:
        completion = completion_map[pid]
        turnaround = completion - arrival
        waiting = turnaround - burst
        results.append({
            "pid": pid,
            "arrival": arrival,
            "burst": burst,
            "start": first_start[pid],
            "completion": completion,
            "turnaround": turnaround,
            "waiting": waiting,
        })

    return results
