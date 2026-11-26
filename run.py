import argparse
import subprocess
import sys
from time import perf_counter

parser = argparse.ArgumentParser(description="Time a Five by Five solver.")
parser.add_argument("-r", "--repeat", type=int, default=1, help="number of runs")
parser.add_argument("-t", "--timeout", type=float, help="time limit per run in seconds")
parser.add_argument("command", nargs=argparse.REMAINDER)
args = parser.parse_args()

if not args.command:
    parser.error("provide a command to run")

if args.repeat < 1:
    parser.error("--repeat must be at least 1")

if args.timeout is not None and not 0 < args.timeout < float("inf"):
    parser.error("--timeout must be a positive, finite number")

times = []
expected_count = None

for attempt in range(1, args.repeat + 1):
    label = f"Run {attempt}/{args.repeat}"
    start = perf_counter()

    try:
        output = subprocess.check_output(args.command, timeout=args.timeout)
    except subprocess.TimeoutExpired:
        print(f"{label} | Timed out after {args.timeout:g} s", file=sys.stderr)
        continue
    except (OSError, subprocess.CalledProcessError) as error:
        sys.exit(f"{label} | {error}")

    elapsed = perf_counter() - start

    if not output.strip().isdigit():
        sys.exit(f"{label} | Expected one nonnegative solution count on stdout.")

    count = int(output.strip())
    if expected_count is not None and count != expected_count:
        sys.exit(f"{label} | Expected count {expected_count}, got {count}.")

    expected_count = count
    times.append(elapsed)
    print(f"{label}: {elapsed:.3f} s")

if times:
    mean = sum(times) / len(times)
    print(f"Count: {expected_count} | Mean: {mean:.3f} s ({len(times)}/{args.repeat} runs)")
