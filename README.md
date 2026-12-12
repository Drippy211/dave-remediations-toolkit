# Dave Remediations Toolkit

Defensive Python tools for Ubuntu/Linux, built as a hands-on portfolio for IT support and SOC/Blue Team work.

## Tools

| Tool | Status | Description |
|------|--------|-------------|
| `healthcheck.py` | Working | Checks disk, memory, and CPU load and flags problems |
| SSH log analyzer | Planned | Detect brute-force login attempts in `auth.log` |
| File integrity monitor | Planned | Detect unauthorized file changes with hashing |
| IR triage collector | Planned | Collect evidence from a system into a report |

## health check

### Requirements
- Ubuntu/Linux (reads `/proc/meminfo`, so it will not run on Windows or macOS)
- Python 3.8+ (standard library only, no dependencies)

### Usage
```bash
python3 src/healthcheck.py                  # human-readable report
python3 src/healthcheck.py --json           # machine-readable output
python3 src/healthcheck.py --disk-warn 70   # custom disk threshold (%)
python3 src/healthcheck.py --mem-warn 90    # custom memory threshold (%)
python3 src/healthcheck.py --help           # all options
```

### Example output
```
[paste your real output here]
```

### Exit codes
| Code | Meaning |
|------|---------|
| 0 | All checks OK |
| 1 | At least one check is WARN |

Exit codes let cron jobs and monitoring systems act on results without parsing text.

### How it works
- **Disk:** `shutil.disk_usage` reports used vs. total space.
- **Memory:** reads `MemAvailable` from `/proc/meminfo`. This is real usable memory, because `MemFree` ignores reclaimable cache.
- **Load:** 1-minute load average compared to the CPU core count.

### Limitations
- Linux only.
- Default thresholds (80% disk, 85% memory) are sensible starting points, not universal rules. Adjust them for your environment.
- Checks a single filesystem path per run.
- Load is judged on the 1-minute average only.
- Does not identify *which* process is using resources.

## Running the tests
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
pytest -v
```

## Author
Chakuoth Koy Mayiel | Dave Remediations
Computer Science, cybersecurity focus. Juba, South Sudan.
