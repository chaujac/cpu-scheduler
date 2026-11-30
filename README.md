# SYS.CORE // CPU Scheduling Simulator

**CS 3104N Operating Systems — Final Term Project**  
University of San Carlos • **Group 9** (John Andrew Chua and Bab Amber Moday)

A standalone desktop CPU scheduling simulator written in pure Python (standard library + `tkinter` only — zero external dependencies), featuring a tactical **J.A.R.V.I.S.-style HUD** interface and an isolated, unit-tested scheduling engine.

---

## Usage

```bash
python main.py          # Launch the J.A.R.V.I.S. HUD GUI
python main.py --cli    # Run automated terminal verification tests
python main.py --test   # Alias for --cli
```

### Requirements
- Python 3.10+ (tested on Python 3.14)
- `tkinter` (included in standard Python installers on Windows/macOS; on Debian/Ubuntu install `python3-tk`)

---

## J.A.R.V.I.S. HUD Overview

- **System Header & Telemetry Bar:** Displays `SYS.CORE // CPU SCHEDULER v2.6 — CS 3104N • GROUP 9`, live status badge (`READY`, `SIMULATING`, `VERIFIED`, `INPUT FAULT`), and live telemetry readouts (`PROTOCOL`, `UNITS`, `SPAN`, `CPU UTIL`).
- **Process Queue Matrix:** Scrollable, editable process table (`PID`, `AT`, `BT`) with `+ ADD UNIT`, row delete `×`, `CLEAR`, CSV/JSON file import, and built-in preset buttons (including the Edge Case dataset).
- **Protocol & Execution Panel:** Tactical selector cards for **FCFS**, **SJF**, and **Round Robin** with a dynamic **Time Quantum** dial (`−` / `+` / numeric entry, locked when FCFS or SJF is active), optional **Trace Animation** toggle, and `EXECUTE SIMULATION` trigger.
- **Holographic Gantt Timeline:** Neon-framed process blocks, diagonal hazard-hatched `IDLE` segments, exact boundary tick timestamps, interactive hover tooltips (`[ PID | Start -> End | Dur ]`), and a live Timeline Conservation check (`Total Span = sum(BT) + sum(IDLE)`).
- **Core Metrics & Telemetry Matrix:** Glowing KPI pods for **Average Turnaround Time**, **Average Waiting Time**, and **CPU Utilization %**, plus the styled results grid (`PID`, `AT`, `BT`, `CT`, `TAT`, `WT`) restored to original `input_index` order.
- **Inline HUD Alert Banner:** Displays validation faults cleanly in a crimson inline banner (`[!] INPUT FAULT`) without blocking OS error popups.

---

## Project Structure

| File | Responsibility |
|---|---|
| `main.py` | Entry point: launches the HUD GUI by default, or runs verification suite with `--cli` / `--test` |
| `models.py` | `Process`, `GanttSegment`, `ValidationError`, strict integer parsing & input validation |
| `scheduler.py` | Pure scheduling engines (`run_fcfs`, `run_sjf`, `run_round_robin`), `ScheduleResult`, `verify_timeline` |
| `presets.py` | Built-in datasets (`Edge Case`, `Sample A`, `Sample B`) and CSV/JSON loader |
| `gui.py` | Pure `tkinter` J.A.R.V.I.S. HUD front end (`HudPanel`, `HudKpiPod`, `App`) |
| `.gitignore` | Ignores `__pycache__/`, virtual environments, IDE folders, and build artifacts |

`scheduler.py` and `models.py` have zero `tkinter` imports so the scheduling math can be tested headlessly and audited independently from the UI.

---

## Scheduling Engine & Oral Defense Notes

### Core Rules & Mathematical Invariants
1. **Immutable Burst Time:** `Process.burst_time` is never modified during simulation. Round Robin decrements `Process.remaining_time`, ensuring `TAT = CT - AT` and `WT = TAT - BT` always remain exact.
2. **Explicit `IDLE` Gaps:** Both initial idle gaps (`t = 0` to earliest arrival) and mid-execution idle gaps emit explicit `GanttSegment("IDLE", start, end, is_idle=True)` blocks.
3. **Deterministic Tie-Breaking:**
   - **FCFS (non-preemptive):** `arrival_time` ascending → `input_index` ascending.
   - **SJF (non-preemptive):** among arrived unfinished processes, `burst_time` ascending → `arrival_time` ascending → `input_index` ascending.
   - **Round Robin (preemptive):** `collections.deque` FIFO ready queue; after a time slice completes, newly arrived processes (`arrival_time <= t`) are enqueued **before** the quantum-expired process is re-queued to the tail.
4. **Input-Order Restoration & Conservation:** Results are sorted back by `input_index`, averages are rounded to 2 decimal places, and `verify_timeline()` confirms contiguous segments from `t = 0` with `total_span == sum(BT) + sum(IDLE)`.
5. **Strict Input Validation:** Rejects empty process lists, blank or duplicate PIDs, negative arrival times, non-positive burst times, non-positive time quantum values, and non-integer/boolean inputs.

### Edge-Case Dataset Reference Trace

| PID | AT | BT |
|---|---|---|
| P1 | 5 | 2 |
| P2 | 2 | 3 |
| P3 | 12 | 4 |
| P4 | 2 | 1 |

- **FCFS:** `[0-IDLE-2] [2-P2-5] [5-P4-6] [6-P1-8] [8-IDLE-12] [12-P3-16]`  
  Avg TAT = **3.50** | Avg WT = **1.00** | CPU Util = **62.50%**
- **SJF:** `[0-IDLE-2] [2-P4-3] [3-P2-6] [6-P1-8] [8-IDLE-12] [12-P3-16]`  
  Avg TAT = **3.00** | Avg WT = **0.50** | CPU Util = **62.50%**
- **Round Robin (TQ = 2):** `[0-IDLE-2] [2-P2-4] [4-P4-5] [5-P2-6] [6-P1-8] [8-IDLE-12] [12-P3-14] [14-P3-16]`  
  Avg TAT = **3.50** | Avg WT = **1.00** | CPU Util = **62.50%**
