from detectors import Detectors
from queue import Queue, Empty
from datetime import datetime
from collections import Counter
from scapy.all import sniff, IP, TCP, UDP, wrpcap

class Sniffer:
    def __init__(self, log_panel, alert_panel, chart_widget):
        self.log_panel = log_panel
        self.alert_panel = alert_panel
        self.chart_widget = chart_widget

        self.sniffing_active = False
        self.packet_queue = Queue()
        self.pcap_buffer = []
        self.chart_counter = Counter()

        # Initialize detectors
        self.detectors = Detectors(
            port_scan_threshold=12,
            syn_flood_threshold=40,
            time_window=5,
            blacklist={"45.9.148.200", "185.234.216.25", "192.168.226.131"},
            rules=[
                {"name": "DNS Over TCP", "proto": "TCP", "dport": 53, "alert": "Suspicious DNS over TCP"},
                {"name": "Outbound SSH", "proto": "TCP", "dport": 22, "alert": "SSH connection detected"},
            ]
        )

    def _process_packets(self):
        while self.sniffing_active:
            try:
                pkt = self.packet_queue.get(timeout=1)
            except Empty:
                continue

            if not pkt.haslayer(IP):
                continue

            ip = pkt[IP]
            src, dst = ip.src, ip.dst

            # ------------------------
            # Detection
            # ------------------------
            if self.detectors.detect_blacklist(src):
                self._log_warning(f"Blacklisted IP detected: {src}")

            if pkt.haslayer(TCP):
                tcp = pkt[TCP]

                port_scan_triggered, num_ports = self.detectors.detect_port_scan(src, tcp.dport)
                if port_scan_triggered:
                    self._log_critical(f"Port Scan from {src} → {num_ports} ports")

                if tcp.flags == "S":
                    syn_flood_triggered, count = self.detectors.detect_syn_flood(src)
                    if syn_flood_triggered:
                        self._log_critical(f"SYN Flood from {src} → {count} SYN packets")

                alerts = self.detectors.run_rules("TCP", tcp.dport, src)
                for alert_msg in alerts:
                    self._log_warning(f"[RULE] {alert_msg} from {src}")

                self._log_info(f"[TCP] {src}:{tcp.sport} → {dst}:{tcp.dport} Flags={tcp.flags}")
                self.chart_counter["TCP"] += 1

            elif pkt.haslayer(UDP):
                udp = pkt[UDP]
                alerts = self.detectors.run_rules("UDP", udp.dport, src)
                for alert_msg in alerts:
                    self._log_warning(f"[RULE] {alert_msg} from {src}")

                self._log_info(f"[UDP] {src}:{udp.sport} → {dst}:{udp.dport}")
                self.chart_counter["UDP"] += 1

            # Store packet
            self.pcap_buffer.append(pkt)

            # Update chart
            self._update_chart()
