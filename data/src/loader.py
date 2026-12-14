import csv
import json
from pathlib import Path


def load_processes(filepath):
    """
    Loads process dictionaries from a JSON or CSV file and validates fields.
    Each returned item has: pid (str), arrival (int), burst (int), priority (int).
    """
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"Process file not found: {filepath}")

    suffix = path.suffix.lower()
    if suffix == ".json":
        with path.open("r", encoding="utf-8") as f:
            raw_items = json.load(f)
    elif suffix == ".csv":
        with path.open("r", encoding="utf-8", newline="") as f:
            raw_items = list(csv.DictReader(f))
    else:
        raise ValueError(f"Unsupported file format '{suffix}'. Use .json or .csv.")

    if not isinstance(raw_items, list) or len(raw_items) == 0:
        raise ValueError("Process list must be a non-empty list of records.")

    processes = []
    for idx, item in enumerate(raw_items):
        pid = str(item.get("pid", f"P{idx + 1}")).strip()
        if not pid:
            raise ValueError(f"Missing pid at index {idx}.")
        arrival = int(item["arrival"])
        burst = int(item["burst"])
        priority = int(item.get("priority", 1))
        if arrival < 0 or burst <= 0:
            raise ValueError(f"Invalid arrival ({arrival}) or burst ({burst}) for {pid}.")
        processes.append({
            "pid": pid,
            "arrival": arrival,
            "burst": burst,
            "priority": priority,
        })

    return processes
