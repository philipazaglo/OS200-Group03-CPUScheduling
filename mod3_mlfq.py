from collections import deque


def run_mlfq(processes, quanta=(2, 4, 8), context_switch_cost=0):
    """
    Multi-Level Feedback Queue scheduling with optional context-switch time cost.
    Processes start in queue 0 and demote to lower-priority queues if they use their full quantum.
    """
    ordered = sorted(processes, key=lambda p: (p["arrival"], p["pid"]))
    rem_burst = {p["pid"]: p["burst"] for p in ordered}
    start_times = {}
    completion_times = {}
    segments_by_pid = {p["pid"]: [] for p in ordered}
    trace = []

    num_queues = len(quanta)
    queues = [deque() for _ in range(num_queues)]
    idx = 0
    n = len(ordered)
    t = 0
    done = 0
    ctx_switches = 0
    last_pid = None

    while done < n:
        while idx < n and ordered[idx]["arrival"] <= t:
            queues[0].append(ordered[idx]["pid"])
            idx += 1

        q_idx = next((i for i, q in enumerate(queues) if q), None)
        if q_idx is None:
            next_arr = min(p["arrival"] for p in ordered if rem_burst[p["pid"]] > 0)
            trace.append(f"t={t}..{next_arr}: CPU idle")
            t = next_arr
            continue

        pid = queues[q_idx].popleft()
        if last_pid is not None and last_pid != pid:
            ctx_switches += 1
            if context_switch_cost > 0:
                trace.append(f"t={t}..{t + context_switch_cost}: context switch ({context_switch_cost}u)")
                t += context_switch_cost
                while idx < n and ordered[idx]["arrival"] <= t:
                    queues[0].append(ordered[idx]["pid"])
                    idx += 1
        last_pid = pid

        if pid not in start_times:
            start_times[pid] = t

        slice_len = min(quanta[q_idx], rem_burst[pid])
        seg_start = t
        t += slice_len
        rem_burst[pid] -= slice_len
        segments_by_pid[pid].append((seg_start, t))

        while idx < n and ordered[idx]["arrival"] <= t:
            queues[0].append(ordered[idx]["pid"])
            idx += 1

        if rem_burst[pid] == 0:
            completion_times[pid] = t
            done += 1
            trace.append(f"t={seg_start}..{t}: {pid} finished in Q{q_idx}")
        elif slice_len == quanta[q_idx] and q_idx + 1 < num_queues:
            queues[q_idx + 1].append(pid)
            trace.append(f"t={seg_start}..{t}: {pid} used full Q{q_idx} quantum -> demoted to Q{q_idx + 1}")
        else:
            queues[q_idx].append(pid)
            trace.append(f"t={seg_start}..{t}: {pid} stays in Q{q_idx} (rem={rem_burst[pid]})")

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
