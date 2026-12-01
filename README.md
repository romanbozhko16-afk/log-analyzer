# Log Analyzer

A lightweight Python CLI tool that reads server log files, filters error entries, detects users with repeated failed login attempts, and prints a summary report.

## Features

- Parses structured log lines and safely ignores malformed or empty lines
- Filters `ERROR` level events from raw logs
- Detects potential brute-force login attempts using a configurable threshold (default: 3 failed logins)
- Outputs a clean summary report directly to the terminal

## Expected Log Format

```text
[HH:MM:SS] LEVEL user=USERNAME Message text
```

Example:

```text
[10:02:05] ERROR user=ivan Failed login
```

## How to Run

1. Make sure Python 3 is installed.
2. Run the script from the project folder:

```bash
python3 log_analyzer.py
```

## Example Output

```text
=== LOG ANALYSIS REPORT ===
Total lines: 8
Errors found: 4
Suspicious users: ivan
```

## Project Structure

- `log_analyzer.py` — core log parsing, filtering, brute-force detection, and reporting logic
- `server.log` — sample log file for testing
