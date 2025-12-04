import subprocess
import platform
import csv
from datetime import datetime
import os
import time

LOG_DIR = "logs"
LOG_FILE = os.path.join(LOG_DIR, "ping_log.csv")

def ping_once(host: str) -> bool:
    param = "-n" if platform.system().lower() == "windows" else "-c"
    command = ["ping", param, "1", host]

    try:
        result = subprocess.run(
            command,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
        return result.returncode == 0
    except Exception as e:
        print(f"Error pinging {host}: {e}")
        return False

def ensure_log_file():
    # Create logs folder + CSV with header if needed
    os.makedirs(LOG_DIR, exist_ok=True)
    if not os.path.exists(LOG_FILE):
        with open(LOG_FILE, mode="w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["timestamp", "host", "status"])

def log_ping_result(host: str, is_up: bool):
    timestamp = datetime.now().isoformat(timespec="seconds")
    status = "UP" if is_up else "DOWN"

    with open(LOG_FILE, mode="a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([timestamp, host, status])

    print(f"[{timestamp}] {host} -> {status}")

def monitor_single_host(host: str, interval_seconds: int = 5):
    ensure_log_file()
    print(f"Monitoring {host} every {interval_seconds} seconds. Press Ctrl+C to stop.")
    try:
        while True:
            is_up = ping_once(host)
            log_ping_result(host, is_up)
            time.sleep(interval_seconds)
    except KeyboardInterrupt:
        print("\nStopped monitoring.")


# if __name__ == "__main__":
#     host = "127.0.0.1"  # change this to any IP you want to test
#     monitor_single_host(host, interval_seconds=5)

def monitor_multiple_hosts(hosts, interval_seconds: int = 10):
    ensure_log_file()
    print(f"Monitoring hosts: {', '.join(hosts)}")
    print(f"Interval: {interval_seconds} seconds. Press Ctrl+C to stop.")

    try:
        while True:
            for host in hosts:
                is_up = ping_once(host)
                log_ping_result(host, is_up)
            time.sleep(interval_seconds)
    except KeyboardInterrupt:
        print("\nStopped monitoring all hosts.")


if __name__ == "__main__":
    hosts_to_monitor = [
        "127.0.0.1",    # PC
        "8.8.8.8",   # Google DNS
        "1.1.1.1",   # Cloudflare DNS
        "10.57.1.75", #Mobile
        "192.168.56.1"
    ]
    monitor_multiple_hosts(hosts_to_monitor, interval_seconds=10)
