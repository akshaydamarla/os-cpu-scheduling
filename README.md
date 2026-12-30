# OS Lab · CPU scheduling

A seven-tick batch job starts first. Two short interactive jobs arrive just after it. How long must they wait to get the CPU?

Run with Python 3.9+ from the repository root.

```sh
python3 schedule.py jobs.csv --quantum 2
python3 -m unittest -v
```

| Policy | Mean response | Mean waiting | Mean turnaround |
| --- | ---: | ---: | ---: |
| First come, first served | 3.25 | 3.25 | 6.25 |
| Round Robin, quantum 2 | 0.75 | 1.50 | 4.50 |

P3 arrives at tick 2 and first runs at tick 4 under Round Robin. With FCFS it waits until tick 9. P1 pays for that improvement by finishing three ticks later.

## Read the trace

Intervals include the start and exclude the end. A gap in arrivals leaves the CPU idle from tick 10 to 12. The simulator uses one CPU, one burst per job and zero dispatch overhead. Equal arrivals preserve CSV order. Arrivals at the end of a quantum enter the queue before the interrupted job returns.

- Response measures time from arrival to the first dispatch.
- Turnaround measures time from arrival to completion.
- Waiting equals turnaround minus CPU burst time.

Try a quantum of 7. Predict the first dispatch time of P3 before running it. Then change P4's arrival to 5 and check whether the idle period disappears.
