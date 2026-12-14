# OS200-Group03-CPUScheduling

Operating Systems (`OS200`) group project simulating, tracing, visualizing, and comparing CPU scheduling algorithms in Python:
- **First-Come, First-Served (`FCFS`)**
- **Shortest Job First (`SJF`, non-preemptive)**
- **Shortest Remaining Time First (`SRTF`, preemptive)**
- **Round Robin (`RR`)**
- **Priority Scheduling with Aging (`Priority + Aging`)**
- **Multi-Level Feedback Queue (`MLFQ`) with Context-Switch Cost**

## Group Members & Module Ownership

| Member | GitHub / Role | Owned Modules & Responsibilities |
| :--- | :--- | :--- |
| **AZAGLO PHILIP** | Repository Owner | `src/mod1_fcfs_sjf.py` (`run_fcfs`, `run_sjf`, `run_srtf`), `tests/test_mod1.py`, repo setup & PR reviews |
| **GABIREL ASANTE** | Collaborator | `src/mod2_rr_priority.py` (`run_rr`, `run_priority_aging`), `tests/test_mod2.py`, PR reviews |
| **OBEBGAFRIYIE OWUO** | Collaborator | `src/mod3_mlfq.py` (`run_mlfq`), `tests/test_mod3.py`, PR reviews |
| **Shared / Integration** | All Members | `data/`, `src/loader.py`, `src/metrics.py`, `src/visualizer.py`, `main.py`, `README.md` |

## Repository Structure

```text
OS200-Group03-CPUScheduling/
├── README.md
├── requirements.txt
├── main.py
├── data/
│   ├── test_normal.json
│   ├── test_tie_quantum.json
│   └── test_edge_case.json
├── src/
│   ├── __init__.py
│   ├── loader.py
│   ├── metrics.py
│   ├── visualizer.py
│   ├── mod1_fcfs_sjf.py
│   ├── mod2_rr_priority.py
│   └── mod3_mlfq.py
└── tests/
    ├── test_mod1.py
    ├── test_mod2.py
    └── test_mod3.py
