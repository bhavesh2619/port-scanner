# Port Scanner

A simple TCP port scanner tool written in Python that scans a target host for open ports.

## Features

- **TCP Port Scanning**: Performs TCP connect scans against specified port ranges
- **Multi-threaded**: Uses threading for faster scanning (default 100 threads)
- **Detailed Logging**: Saves scan results to `scan_results.txt`
- **Port Status Detection**: Identifies OPEN, CLOSED, TIMEOUT, and ERROR states
- **Customizable**: Adjustable timeout, thread count, and port ranges

## Requirements

- Python 3.x
- No external dependencies (uses standard library only)

## Usage

Run the scanner:

```bash
python port_scanner.py
```

When prompted, enter:
- **Target host**: IP address or domain name (e.g., `192.168.1.1` or `example.com`)
- **Start port**: Beginning port number (1-65535)
- **End port**: Ending port number (1-65535)

Example:
```
Enter target host (IP/domain): 192.168.1.1
Enter start port: 20
Enter end port: 80
```

## Output

- **Console**: Real-time display of port scan results
- **Log file**: Detailed results saved to `scan_results.txt`

## Configuration

Edit the constants in `port_scanner.py` to customize:
- `DEFAULT_TIMEOUT_SECONDS`: Timeout for each port (default: 1.0 seconds)
- `DEFAULT_THREAD_COUNT`: Number of scanning threads (default: 100)
- `LOG_FILE`: Output log file name (default: `scan_results.txt`)

## Disclaimer

Use this tool only on systems you own or have explicit permission to scan. Unauthorized port scanning may be illegal.
