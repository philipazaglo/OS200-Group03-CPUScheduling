def build_gantt_timeline(rows):
    """
    Converts execution segments into (pid, start, end) intervals for plotting or display.
    """
    segments = []
    for r in rows:
        if "segments" in r and r["segments"]:
            for seg_start, seg_end in r["segments"]:
                segments.append((r["pid"], seg_start, seg_end))
        else:
            segments.append((r["pid"], r["start"], r["completion"]))
    segments.sort(key=lambda s: (s[1], s[2], s[0]))
    return segments


def render_gantt(title, rows, save_path=None):
    """
    Renders a Gantt chart using matplotlib if available; otherwise prints a text timeline.
    """
    segments = build_gantt_timeline(rows)
    try:
        import matplotlib.pyplot as plt

        fig, ax = plt.subplots(figsize=(8, 2.5))
        for pid, start, end in segments:
            duration = max(0, end - start)
            ax.barh(0, duration, left=start, height=0.45, edgecolor="black")
            if duration > 0:
                ax.text(start + duration / 2, 0, pid, ha="center", va="center", fontsize=9)

        ax.set_yticks([])
        ax.set_xlabel("Time")
        ax.set_title(title)
        ax.grid(axis="x", linestyle="--", alpha=0.5)
        plt.tight_layout()
        if save_path:
            plt.savefig(save_path)
            plt.close(fig)
        else:
            plt.show()
    except ImportError:
        print(f"Gantt Timeline ({title}):")
        for pid, start, end in segments:
            print(f"  [{start} -> {end}] {pid}")
