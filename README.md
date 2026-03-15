# TCP Port Scanner

A simple Python project that scans a target host for open TCP ports using socket connections and worker threads.

This project is designed as a beginner-to-intermediate networking exercise. It demonstrates basic port scanning, host resolution, multithreading with a queue, timeout handling, and logging scan results to a file.

## Features

- Scan a single host by IP address or domain name
- Scan any user-defined port range
- Use multiple threads for faster scanning
- Detect and report open, closed, and timeout results
- Print live results in the terminal
- Save scan details to `scan_results.txt`
- Handle invalid input and common network errors gracefully

## Requirements

- Python 3
- Standard library modules only:
	- `socket`
	- `threading`
	- `queue`
	- `datetime`

No external packages are required.

## Project Files

- `port_scanner.py` - main scanner script
- `scan_results.txt` - output log file created or updated after a scan

## How It Works

1. The program asks for a target host.
2. It asks for a start port and end port.
3. The host is resolved to an IP address.
4. A queue is filled with all ports in the selected range.
5. Worker threads attempt TCP connections to each port.
6. Results are printed to the console and stored in a log file.
7. A scan summary is displayed at the end.

## Run The Scanner

```bash
python3 port_scanner.py
```

You will be prompted to enter:

- Target host
- Start port
- End port

## Example

Example input:

```text
Enter target host (IP/domain): scanme.nmap.org
Enter start port: 1
Enter end port: 100
```

Example console output:

```text
TCP Port Scanner
------------------------------------------------------------
Resolving host: scanme.nmap.org
Scanning target: scanme.nmap.org (45.33.32.156)
Port range: 1-100
Port 22    OPEN
Port 80    OPEN

------------------------------------------------------------
Scan summary
Completed at: 2026-03-15 06:23:16
OPEN ports: 22, 80
TIMEOUT ports: None
Results saved to: scan_results.txt
Scan completed
```

## Log File

Each scan appends a timestamped report to `scan_results.txt`, including:

- Scan start and end time
- Target host and resolved IP
- Port range
- Open ports
- Timeout ports
- Detailed result for every scanned port

## Error Handling

The scanner includes basic handling for:

- Invalid hostnames or failed DNS resolution
- Invalid port values
- Socket timeouts
- General network-related errors
- Keyboard interruption during a scan

## Notes

- This tool performs a TCP connect scan.
- It scans one host at a time.
- It is intended for learning and local or authorized testing.# syntecxhub_port_scanner
