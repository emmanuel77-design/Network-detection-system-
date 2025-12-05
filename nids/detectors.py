import time
from collections import defaultdict

class Detectors:
    """
    Collection of detection algorithms for NIDS:
    - Port Scan
    - SYN Flood
    - Blacklist
    - Custom rules
    """

    def __init__(self, port_scan_threshold=12, syn_flood_threshold=40, time_window=5, blacklist=None, rules=None):
        self.PORT_SCAN_THRESHOLD = port_scan_threshold
        self.SYN_FLOOD_THRESHOLD = syn_flood_threshold
        self.TIME_WINDOW = time_window

        self.BLACKLIST = blacklist or set()
        self.RULES = rules or []

        # Activity trackers
        self.port_activity = defaultdict(list)
        self.syn_activity = defaultdict(list)

    # -------------------------
    # Port Scan Detection
    # -------------------------
    def detect_port_scan(self, src_ip, dport):
        now = time.time()
        self.port_activity[src_ip].append((dport, now))
        self.port_activity[src_ip] = [(p, t) for p, t in self.port_activity[src_ip] if now - t <= self.TIME_WINDOW]
        uniq_ports = {p for p, _ in self.port_activity[src_ip]}
        if len(uniq_ports) >= self.PORT_SCAN_THRESHOLD:
            self.port_activity[src_ip].clear()
            return True, len(uniq_ports)
        return False, len(uniq_ports)

    # -------------------------
    # SYN Flood Detection
    # -------------------------
    def detect_syn_flood(self, src_ip):
        now = time.time()
        self.syn_activity[src_ip].append(now)
        self.syn_activity[src_ip] = [t for t in self.syn_activity[src_ip] if now - t <= self.TIME_WINDOW]
        if len(self.syn_activity[src_ip]) >= self.SYN_FLOOD_THRESHOLD:
            self.syn_activity[src_ip].clear()
            return True, len(self.syn_activity[src_ip])
        return False, len(self.syn_activity[src_ip])

    # -------------------------
    # Blacklist Detection
    # -------------------------
    def detect_blacklist(self, src_ip):
        return src_ip in self.BLACKLIST

    # -------------------------
    # Rule-based Detection
    # -------------------------
    def run_rules(self, proto, dport, src_ip):
        alerts = []
        for rule in self.RULES:
            if rule["proto"] == proto and rule["dport"] == dport:
                alerts.append(rule["alert"])
        return alerts
