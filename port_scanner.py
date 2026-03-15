import queue
import socket
import threading
from datetime import datetime


DEFAULT_TIMEOUT_SECONDS = 1.0
DEFAULT_THREAD_COUNT = 100
LOG_FILE = "scan_results.txt"


def scan_port(target_ip, port, timeout=DEFAULT_TIMEOUT_SECONDS):
    """Perform a TCP connect scan against a single port."""
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(timeout)

    try:
        result = sock.connect_ex((target_ip, port))
        if result == 0:
            return "OPEN"
        if result in (111, 61, 10061):
            return "CLOSED"
        return "CLOSED"
    except socket.timeout:
        return "TIMEOUT"
    except socket.gaierror:
        return "ERROR"
    except OSError:
        return "ERROR"
    finally:
        sock.close()


def worker(target_ip, task_queue, results, lock):
    while True:
        port = task_queue.get()
        if port is None:
            task_queue.task_done()
            break

        status = scan_port(target_ip, port)
        with lock:
            results[port] = status
            print(f"Port {port:<5} {status}")

        task_queue.task_done()


def validate_port_range(start_port, end_port):
    if not (1 <= start_port <= 65535 and 1 <= end_port <= 65535):
        raise ValueError("Ports must be between 1 and 65535.")
    if start_port > end_port:
        raise ValueError("Start port must be less than or equal to end port.")


def log_results(
    target_host,
    target_ip,
    start_port,
    end_port,
    started_at,
    ended_at,
    results,
    file_path=LOG_FILE,
):
    lines = []
    lines.append("=" * 60)
    lines.append(f"Scan started: {started_at.strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append(f"Scan ended:   {ended_at.strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append(f"Target: {target_host} ({target_ip})")
    lines.append(f"Port range: {start_port}-{end_port}")

    open_ports = [port for port, status in sorted(results.items()) if status == "OPEN"]
    timeout_ports = [port for port, status in sorted(results.items()) if status == "TIMEOUT"]

    lines.append(f"Open ports: {', '.join(map(str, open_ports)) if open_ports else 'None'}")
    lines.append(f"Timeout ports: {', '.join(map(str, timeout_ports)) if timeout_ports else 'None'}")
    lines.append("Detailed results:")

    for port in sorted(results):
        lines.append(f"Port {port:<5} {results[port]}")

    lines.append("")

    with open(file_path, "a", encoding="utf-8") as log_file:
        log_file.write("\n".join(lines))


def main():
    print("TCP Port Scanner")
    print("-" * 60)

    try:
        target_host = input("Enter target host (IP/domain): ").strip()
        start_port = int(input("Enter start port: ").strip())
        end_port = int(input("Enter end port: ").strip())

        validate_port_range(start_port, end_port)

        print(f"\nResolving host: {target_host}")
        target_ip = socket.gethostbyname(target_host)
        print(f"Scanning target: {target_host} ({target_ip})")
        print(f"Port range: {start_port}-{end_port}")

        started_at = datetime.now()

        task_queue = queue.Queue()
        results = {}
        lock = threading.Lock()

        for port in range(start_port, end_port + 1):
            task_queue.put(port)

        total_ports = end_port - start_port + 1
        thread_count = min(DEFAULT_THREAD_COUNT, total_ports)
        threads = []

        for _ in range(thread_count):
            thread = threading.Thread(
                target=worker,
                args=(target_ip, task_queue, results, lock),
                daemon=True,
            )
            thread.start()
            threads.append(thread)

        task_queue.join()

        for _ in threads:
            task_queue.put(None)

        for thread in threads:
            thread.join()

        ended_at = datetime.now()

        open_ports = [port for port, status in sorted(results.items()) if status == "OPEN"]
        timeout_ports = [port for port, status in sorted(results.items()) if status == "TIMEOUT"]

        print("\n" + "-" * 60)
        print("Scan summary")
        print(f"Completed at: {ended_at.strftime('%Y-%m-%d %H:%M:%S')}")
        if open_ports:
            print(f"OPEN ports: {', '.join(map(str, open_ports))}")
        else:
            print("OPEN ports: None")

        if timeout_ports:
            print(f"TIMEOUT ports: {', '.join(map(str, timeout_ports))}")
        else:
            print("TIMEOUT ports: None")

        log_results(
            target_host=target_host,
            target_ip=target_ip,
            start_port=start_port,
            end_port=end_port,
            started_at=started_at,
            ended_at=ended_at,
            results=results,
        )

        print(f"Results saved to: {LOG_FILE}")
        print("Scan completed")

    except ValueError as error:
        print(f"Input error: {error}")
    except socket.gaierror:
        print("Error: Invalid host address or DNS resolution failed.")
    except KeyboardInterrupt:
        print("\nScan interrupted by user.")
    except OSError as error:
        print(f"Network error: {error}")


if __name__ == "__main__":
    main()
