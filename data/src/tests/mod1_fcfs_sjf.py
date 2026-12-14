def run_fcfs(processes):
    """Non-preemptive First-Come, First-Served with trace log."""
    ordered = sorted(processes, key=lambda p: (p["arrival"], p["pid"]))
    current_time = 0
    rows = []
    trace = []

    for p in ordered:
        if current_time < p["arrival"]:
            trace.append(f"t={current_time}..{p['arrival']}: CPU idle")
            current_time = p["arrival"]
        start = current_time
        completion = start + p["burst"]
        trace.append(f"t={start}..{completion}: {p['pid']} runs (FCFS)")
        rows.append({
            "pid": p["pid"],
            "arrival": p["arrival"],
            "burst": p["burst"],
            "start": start,
            "completion": completion,
            "segments": [(start, completion)],
        })
        current_time = completion

    return rows, trace, 0


def run_sjf(processes):
    """Non-preemptive Shortest Job First with trace log."""
    remaining = [dict(p) for p in processes]
    current_time = 0
    rows = []
    trace = []

    while remaining:
        available = [p for p in remaining if p["arrival"] <= current_time]
        if not available:
            next_arr = min(p["arrival"] for p in remaining)
            trace.append(f"t={current_time}..{next_arr}: CPU idle")
            current_time = next_arr
            continue

        chosen = min(available, key=lambda p: (p["burst"], p["arrival"], p["pid"]))
        remaining.remove(chosen)
        start = current_time
        completion = start + chosen["burst"]
        trace.append(f"t={start}..{completion}: {chosen['pid']} runs (SJF burst={chosen['burst']})")
        rows.append({
            "pid": chosen["pid"],
            "arrival": chosen["arrival"],
            "burst": chosen["burst"],
            "start": start,
            "completion": completion,
            "segments": [(start, completion)],
        })
        current_time = completion

    return rows, trace, 0


def run_srtf(processes):
    """Preemptive Shortest Remaining Time First with trace log."""
    ordered = sorted(processes, key=lambda p: (p["arrival"], p["pid"]))
    rem_burst = {p["pid"]: p["burst"] for p in ordered}
    start_times = {}
    completion_times = {}
    segments_by_pid = {p["pid"]: [] for p in ordered}
    trace = []

    t = 0
    done = 0
    n = len(ordered)
    active_pid = None
    seg_start = None
    ctx_switches = 0

    while done < n:
        ready = [p for p in ordered if p["arrival"] <= t and rem_burst[p["pid"]] > 0]
        if not ready:
            if active_pid is not None:
                segments_by_pid[active_pid].append((seg_start, t))
                trace.append(f"t={seg_start}..{t}: {active_pid} runs (SRTF)")
                active_pid = None
                seg_start = None
            next_arr = min(p["arrival"] for p in ordered if rem_burst[p["pid"]] > 0)
            trace.append(f"t={t}..{next_arr}: CPU idle")
            t = next_arr
            continue

        chosen = min(ready, key=lambda p: (rem_burst[p["pid"]], p["arrival"], p["pid"]))
        pid = chosen["pid"]

        if active_pid != pid:
            if active_pid is not None:
                segments_by_pid[active_pid].append((seg_start, t))
                trace.append(f"t={seg_start}..{t}: {active_pid} preempted for {pid}")
                ctx_switches += 1
            active_pid = pid
            seg_start = t
            if pid not in start_times:
                start_times[pid] = t

        rem_burst[pid] -= 1
        t += 1

        if rem_burst[pid] == 0:
            segments_by_pid[pid].append((seg_start, t))
            trace.append(f"t={seg_start}..{t}: {pid} completes (SRTF)")
            completion_times[pid] = t
            done += 1
            active_pid = None
            seg_start = None

    rows = []
    for p in ordered:
        pid = p["pid"]
        rows.append({
            "pid": pid,
            "arrival": p["arrival"],
            "burst": p["burst"],
            "start": start_times[pid],
            "completion": completion_times[pid],
            "segments": segments_by_pid[pid],
        })

    return rows, trace, ctx_switches
