"""main.py - entry point.  python main.py -> GUI | python main.py --cli / --test -> terminal verification."""

import sys
from models import ValidationError, validate_processes, validate_quantum
from presets import PRESETS
from scheduler import run_fcfs, run_round_robin, run_sjf, verify_timeline


def _check_edge_case():
    """Verify exact Gantt intervals, per-process metrics, and averages on the Edge Case preset."""
    procs = validate_processes(PRESETS["Edge Case"])
    original_bts = [p.burst_time for p in procs]

    expected_cases = {
        "FCFS": {
            "res": run_fcfs(procs),
            "gantt": [(0, "IDLE", 2), (2, "P2", 5), (5, "P4", 6), (6, "P1", 8), (8, "IDLE", 12), (12, "P3", 16)],
            "metrics": {"P1": (8, 3, 1), "P2": (5, 3, 0), "P3": (16, 4, 0), "P4": (6, 4, 3)},
            "avgs": (3.50, 1.00, 62.50),
        },
        "SJF": {
            "res": run_sjf(procs),
            "gantt": [(0, "IDLE", 2), (2, "P4", 3), (3, "P2", 6), (6, "P1", 8), (8, "IDLE", 12), (12, "P3", 16)],
            "metrics": {"P1": (8, 3, 1), "P2": (6, 4, 1), "P3": (16, 4, 0), "P4": (3, 1, 0)},
            "avgs": (3.00, 0.50, 62.50),
        },
        "RR": {
            "res": run_round_robin(procs, 2),
            "gantt": [
                (0, "IDLE", 2),
                (2, "P2", 4),
                (4, "P4", 5),
                (5, "P2", 6),
                (6, "P1", 8),
                (8, "IDLE", 12),
                (12, "P3", 14),
                (14, "P3", 16),
            ],
            "metrics": {"P1": (8, 3, 1), "P2": (6, 4, 1), "P3": (16, 4, 0), "P4": (5, 3, 2)},
            "avgs": (3.50, 1.00, 62.50),
        },
    }

    for algo, spec in expected_cases.items():
        res = spec["res"]
        assert [p.pid for p in res.processes] == ["P1", "P2", "P3", "P4"], f"{algo} lost input order"
        assert [p.burst_time for p in res.processes] == original_bts, f"{algo} mutated burst_time"
        assert [(s.start, s.label, s.end) for s in res.segments] == spec["gantt"], f"{algo} Gantt mismatch"
        for p in res.processes:
            got = (p.completion_time, p.turnaround_time, p.waiting_time)
            assert got == spec["metrics"][p.pid], f"{algo} {p.pid} expected {spec['metrics'][p.pid]}, got {got}"
        assert (res.avg_tat, res.avg_wt, res.cpu_utilization) == spec["avgs"], f"{algo} average mismatch"
        assert verify_timeline(res), f"{algo} timeline conservation failed"

    # Caller's original Process objects must remain untouched (remaining_time == burst_time)
    assert [p.remaining_time for p in procs] == original_bts


def cli():
    for name, rows in PRESETS.items():
        procs = validate_processes(rows)
        for algo, res in (
            ("FCFS", run_fcfs(procs)),
            ("SJF", run_sjf(procs)),
            ("RR (TQ=2)", run_round_robin(procs, 2)),
        ):
            print(f"\n== {name} / {algo} ==")
            print("Gantt:", " ".join(f"[{s.start}-{s.label}-{s.end}]" for s in res.segments))
            for p in res.processes:
                print(
                    f"  {p.pid}: AT={p.arrival_time} BT={p.burst_time} CT={p.completion_time} "
                    f"TAT={p.turnaround_time} WT={p.waiting_time}"
                )
            print(
                f"  Avg TAT={res.avg_tat:.2f}  Avg WT={res.avg_wt:.2f}  "
                f"CPU Util={res.cpu_utilization:.2f}%  timeline_ok={verify_timeline(res)}"
            )
            assert verify_timeline(res)

    _check_edge_case()

    # Round Robin preemption tie-break test: arrival at exact quantum boundary must queue BEFORE preempted process
    rr_tie_procs = validate_processes([("P1", 0, 4), ("P2", 2, 2)])
    rr_tie_res = run_round_robin(rr_tie_procs, 2)
    assert [(s.start, s.label, s.end) for s in rr_tie_res.segments] == [
        (0, "P1", 2),
        (2, "P2", 4),
        (4, "P1", 6),
    ], "RR must enqueue new arrivals at t=2 before re-queueing preempted P1"

    for bad in (
        [],
        [("", 0, 1)],
        [("   ", 0, 1)],
        [("P1", 0, 2), ("P1", 1, 3)],
        [("P1", -1, 1)],
        [("P1", 0, 0)],
        [("P1", 0, -3)],
        [("P1", "x", 1)],
        [("P1", 0, 2.5)],
    ):
        try:
            validate_processes(bad)
            raise SystemExit(f"validation missed {bad}")
        except ValidationError as e:
            print("rejected process input:", e)

    for bad_tq in (0, -2, "0", "1.5", "", "abc", True):
        try:
            validate_quantum(bad_tq)
            raise SystemExit(f"quantum validation missed {bad_tq!r}")
        except ValidationError as e:
            print("rejected quantum:", e)

    for fn in (run_fcfs, run_sjf, lambda p: run_round_robin(p, 2)):
        try:
            fn([])
            raise SystemExit("scheduler accepted empty process list")
        except ValidationError as e:
            print("rejected empty scheduler call:", e)

    print("\nAll checks passed.")


if __name__ == "__main__":
    if "--cli" in sys.argv or "--test" in sys.argv:
        cli()
    else:
        from gui import App  # imported lazily so --cli / --test works without a display

        App().mainloop()
