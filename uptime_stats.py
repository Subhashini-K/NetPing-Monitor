import csv
from collections import defaultdict
import os
import matplotlib.pyplot as plt

LOG_DIR = "logs"
LOG_FILE = os.path.join(LOG_DIR, "ping_log.csv")

def calculate_uptime():
    total_counts = defaultdict(int)
    up_counts = defaultdict(int)

    if not os.path.exists(LOG_FILE):
        print("No log file found. Run ping_logger.py first to generate logs.")
        return None

    with open(LOG_FILE, mode="r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            host = row["host"]
            status = row["status"]
            total_counts[host] += 1
            if status == "UP":
                up_counts[host] += 1

    uptime_percentages = {}
    for host in total_counts:
        uptime = (up_counts[host] / total_counts[host]) * 100
        uptime_percentages[host] = uptime

    return uptime_percentages

def show_uptime_stats():
    uptime_data = calculate_uptime()
    if not uptime_data:
        return

    print("\n=== Uptime Report ===")
    for host, uptime in uptime_data.items():
        print(f"{host}: {uptime:.2f}% UP")

    # Prepare data for bar chart
    hosts = list(uptime_data.keys())
    uptimes = [uptime_data[h] for h in hosts]

    plt.figure()
    plt.bar(hosts, uptimes)
    plt.xlabel("Host")
    plt.ylabel("Uptime (%)")
    plt.title("Device Uptime Based on Ping Logs")
    plt.ylim(0, 100)
    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    show_uptime_stats()
