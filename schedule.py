"""Single-core CPU scheduling with zero context-switch cost."""
import argparse
import csv
from collections import deque
from typing import NamedTuple


class Job(NamedTuple):
    name: str
    arrival: int
    burst: int


def simulate(jobs, quantum=None):
    if quantum is not None and quantum <= 0:
        raise ValueError("quantum must be positive")
    ordered = sorted(jobs, key=lambda p: p.arrival)
    left = {p.name: p.burst for p in ordered}
    if len(left) != len(ordered) or not ordered:
        raise ValueError("provide at least one job with unique names")
    if any(p.arrival < 0 or p.burst <= 0 or not p.name or p.name == "IDLE" for p in ordered):
        raise ValueError("invalid name, arrival or burst")
    pending, ready = deque(ordered), deque()
    first, finish, trace = {}, {}, []
    now = 0
    while pending or ready:
        if not ready and pending[0].arrival > now:
            trace.append(("IDLE", now, pending[0].arrival))
            now = pending[0].arrival
        while pending and pending[0].arrival <= now:
            ready.append(pending.popleft())
        p = ready.popleft()
        first.setdefault(p.name, now)
        duration = min(left[p.name], quantum or p.burst)
        trace.append((p.name, now, now + duration))
        now += duration
        left[p.name] -= duration
        # Arrivals at the slice boundary queue ahead of the interrupted job.
        while pending and pending[0].arrival <= now:
            ready.append(pending.popleft())
        if left[p.name]:
            ready.append(p)
        else:
            finish[p.name] = now

    stats = {}
    for p in ordered:
        turn = finish[p.name] - p.arrival
        stats[p.name] = (first[p.name] - p.arrival, turn - p.burst, turn)
    return trace, stats


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("file", type=argparse.FileType("r"))
    cli.add_argument("--quantum", type=int, default=2)
    args = cli.parse_args()
    try:
        jobs = [Job(r["name"], int(r["arrival"]), int(r["burst"])) for r in csv.DictReader(args.file)]
        for label, quantum in [("FCFS", None), ("Round Robin", args.quantum)]:
            timeline, metrics = simulate(jobs, quantum)
            print(label, " ".join(f"{job}[{a},{b})" for job, a, b in timeline))
            print("job   response   waiting   turnaround")
            for name, values in metrics.items():
                print(f"{name:5}", *(f"{v:9}" for v in values))
            print("mean ", *(f"{sum(col)/len(col):9.2f}" for col in zip(*metrics.values())))
    except (KeyError, ValueError, TypeError) as e:
        cli.error(str(e))
