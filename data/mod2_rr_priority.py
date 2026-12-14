from collections import deque


def run_rr(processes, quantum=2):
    """Preemptive Round Robin with fixed time quantum and trace log."""
    if quantum <= 0:
        raise ValueError("quantum must be greater than 0")

    ordered = sorted(processes, key=lambda p: (p["arrival"], p["pid"]))
    rem_burst = {p["pid"]: p["burst"] for p in ordered}
    start_times = {}
    completion_times = {}
    segments_by_pid = {p["pid"]: [] for p in ordered}
    trace = []

    idx = 0
    n = len(ordered)
    t = 0
    ready = deque()
    ctx_switches = 0
    last_pid = None

    while idx < n or ready:
        if not ready and idx < n and t < ordered[idx]["arrival"]:
            trace.append(f"t={t}..{ordered[idx]['arrival']}: CPU idle")
            t = ordered[idx]["arrival"]

        while idx < n and ordered[idx]["arrival"] <= t:
            ready.append(ordered[idx]["pid"])
            idx += 1

        pid = ready.popleft()
        if last_pid is not None and last_pid != pid:
            ctx_switches += 1
        last_pid = pid

        if pid not in start_times:
            start_times[pid] = t

        run_slice = min(quantum, rem_burst[pid])
        seg_start = t
        t += run_slice
        rem_burst[pid] -= run_slice
        segments_by_pid[pid].append((seg_start, t))

        while idx < n and ordered[idx]["arrival"] <= t:
            ready.append(ordered[idx]["pid"])
            idx += 1

        if rem_burst[pid] > 0:
            ready.append(pid)
            trace.append(f"t={seg_start}..{t}: {pid} ran {run_slice}u (rem={rem_burst[pid]}), re-queued")
        else:
            completion_times[pid] = t
            trace.append(f"t={seg_start}..{t}: {pid} ran {run_slice}u and finished")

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


def run_priority_aging(processes, aging_step=1):
    """
    Non-preemptive priority scheduling with aging (lower number = higher priority).
    Each waiting unit reduces effective priority by aging_step (min 0).
    """
    remaining = [dict(p) for p in processes]
    t = 0
    rows = []
    trace = []
    ctx_switches = 0
    last_pid = None

    while remaining:
        available = [p for p in remaining if p["arrival"] <= t]
        if not available:
            next_arr = min(p["arrival"] for p in remaining)
            trace.append(f"t={t}..{next_arr}: CPU idle")
            t = next_arr
            continue

        def effective_prio(proc):
            wait_units = max(0, t - proc["arrival"])
            return max(0, proc["priority"] - wait_units * aging_step)

        chosen = min(available, key=lambda p: (effective_prio(p), p["arrival"], p["pid"]))
        remaining.remove(chosen)

        if last_pid is not None and last_pid != chosen["pid"]:
            ctx_switches += 1
        last_pid = chosen["pid"]

        start = t
        completion = start + chosen["burst"]
        eff = effective_prio(chosen)
        trace.append(
            f"t={start}..{completion}: {chosen['pid']} runs (base_prio={chosen['priority']}, eff_prio={eff})"
        )
        rows.append({
            "pid": chosen["pid"],
            "arrival": chosen["arrival"],
            "burst": chosen["burst"],
            "start": start,
            "completion": completion,
            "segments": [(start, completion)],
        })
        t = completion

    return rows, trace, ctx_switches
