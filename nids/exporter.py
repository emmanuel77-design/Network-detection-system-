import json
import csv
from scapy.all import wrpcap

class Exporter:
    """
    Handles exporting NIDS logs and packets
    """
    @staticmethod
    def export_txt(logs, path):
        with open(path, "w") as f:
            for log in logs:
                f.write(json.dumps(log) + "\n")

    @staticmethod
    def export_json(logs, path):
        with open(path, "w") as f:
            json.dump(logs, f, indent=4)

    @staticmethod
    def export_csv(logs, path):
        with open(path, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=["time", "level", "src_dst", "message"])
            writer.writeheader()
            writer.writerows(logs)

    @staticmethod
    def export_pcap(packets, path):
        wrpcap(path, packets)
