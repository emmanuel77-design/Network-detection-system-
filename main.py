#!/usr/bin/env python3
import sys
import time
from datetime import datetime
from scapy.all import sniff, IP, TCP, UDP

from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel
from PyQt6.QtCore import Qt, pyqtSignal, QThread

# Modular imports
from ui.log_viewer import LogViewer
from ui.alerts_window import AlertsWindow
from ui.charts import ChartsWidget  # placeholder

# ------------------------------
# CONFIGURATION
# ------------------------------
PORT_SCAN_THRESHOLD = 12
SYN_FLOOD_THRESHOLD = 40
TIME_WINDOW = 5
BLACKLIST = {"45.9.148.200", "185.234.216.25", "192.168.226.131"}  # example
RULES = [
    {"name": "DNS Over TCP", "proto": "TCP", "dport": 53, "alert": "Suspicious DNS over TCP"},
    {"name": "Outbound SSH", "proto": "TCP", "dport": 22, "alert": "SSH connection detected"},
]

# ------------------------------
# Sniffer Thread
# ------------------------------
class SnifferThread(QThread):
    log_signal = pyqtSignal(dict)
    alert_signal = pyqtSignal(dict)
    chart_signal = pyqtSignal(object)

    def __init__(self):
        super().__init__()
        self.sniffing_active = False

    def run(self):
        self.sniffing_active = True
        sniff(filter="ip", prn=self.handle_packet, store=False, stop_filter=lambda x: not self.sniffing_active)

    def stop(self):
        self.sniffing_active = False

    def handle_packet(self, pkt):
        if not pkt.haslayer(IP):
            return

        ip = pkt[IP]
        src, dst = ip.src, ip.dst
        proto = None
        dport = None

        # --- TCP/UDP ---
        if pkt.haslayer(TCP):
            proto = "TCP"
            tcp = pkt[TCP]
            dport = tcp.dport
        elif pkt.haslayer(UDP):
            proto = "UDP"
            udp = pkt[UDP]
            dport = udp.dport

        # --- Blacklist detection ---
        if src in BLACKLIST:
            alert = {"time": datetime.now().strftime("%H:%M:%S"),
                     "message": f"Blacklisted IP detected: {src}",
                     "level": "warning"}
            self.alert_signal.emit(alert)
            self.log_signal.emit(alert)

        # --- Rule-based detection ---
        for rule in RULES:
            if rule["proto"] == proto and rule.get("dport") == dport:
                alert = {"time": datetime.now().strftime("%H:%M:%S"),
                         "message": f"[RULE] {rule['alert']} from {src}",
                         "level": "warning"}
                self.alert_signal.emit(alert)
                self.log_signal.emit(alert)

        # --- Log all packets ---
        log = {"time": datetime.now().strftime("%H:%M:%S"),
               "message": f"{proto} packet: {src} → {dst} dport={dport}",
               "level": "info"}
        self.log_signal.emit(log)

        # --- Update charts ---
        self.chart_signal.emit(pkt)


# ------------------------------
# MAIN APPLICATION
# ------------------------------
class NIDSMain(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Python NIDS")
        self.setGeometry(100, 100, 1200, 700)

        self.current_theme = {
            "bg": "#1e1e1e",
            "fg": "#ffffff",
            "log_bg": "#252526",
            "log_fg": "#ffffff"
        }

        # --- Layouts ---
        main_layout = QVBoxLayout()
        self.setLayout(main_layout)

        # --- Controls ---
        controls_layout = QHBoxLayout()
        self.start_btn = QPushButton("START")
        self.stop_btn = QPushButton("STOP")
        self.theme_btn = QPushButton("TOGGLE THEME")
        controls_layout.addWidget(self.start_btn)
        controls_layout.addWidget(self.stop_btn)
        controls_layout.addWidget(self.theme_btn)
        controls_layout.addStretch()
        main_layout.addLayout(controls_layout)

        # --- UI Components ---
        self.log_panel = LogViewer(self)
        self.alert_panel = AlertsWindow(self)
        self.chart_widget = ChartsWidget(self)

        main_layout.addWidget(QLabel("Logs"))
        main_layout.addWidget(self.log_panel)
        main_layout.addWidget(QLabel("Alerts"))
        main_layout.addWidget(self.alert_panel)
        main_layout.addWidget(QLabel("Charts"))
        main_layout.addWidget(self.chart_widget)

        self.apply_theme_to_all()

        # --- Sniffer Thread ---
        self.sniffer_thread = SnifferThread()
        self.sniffer_thread.log_signal.connect(self.log_panel.add_log)
        self.sniffer_thread.alert_signal.connect(self.alert_panel.add_alert)
        self.sniffer_thread.chart_signal.connect(self.chart_widget.update_chart)

        # --- Button Connections ---
        self.start_btn.clicked.connect(self.start_sniffing)
        self.stop_btn.clicked.connect(self.stop_sniffing)
        self.theme_btn.clicked.connect(self.toggle_theme)

    # ------------------------------
    # Theme
    # ------------------------------
    def toggle_theme(self):
        if self.current_theme["bg"] == "#1e1e1e":
            self.current_theme = {
                "bg": "#ffffff",
                "fg": "#000000",
                "log_bg": "#f0f0f0",
                "log_fg": "#000000"
            }
        else:
            self.current_theme = {
                "bg": "#1e1e1e",
                "fg": "#ffffff",
                "log_bg": "#252526",
                "log_fg": "#ffffff"
            }
        self.apply_theme_to_all()

    def apply_theme_to_all(self):
        self.setStyleSheet(f"background-color: {self.current_theme['bg']}; color: {self.current_theme['fg']}")
        self.log_panel.apply_theme(self.current_theme)
        self.alert_panel.apply_theme(self.current_theme)
        self.chart_widget.apply_theme(self.current_theme)

    # ------------------------------
    # Sniffer Controls
    # ------------------------------
    def start_sniffing(self):
        if not self.sniffer_thread.isRunning():
            self.sniffer_thread.start()
            self.log_panel.add_log({"time": datetime.now().strftime("%H:%M:%S"),
                                    "message": "Sniffing started",
                                    "level": "info"})

    def stop_sniffing(self):
        if self.sniffer_thread.isRunning():
            self.sniffer_thread.stop()
            self.sniffer_thread.wait()
            self.log_panel.add_log({"time": datetime.now().strftime("%H:%M:%S"),
                                    "message": "Sniffing stopped",
                                    "level": "warning"})


# ------------------------------
# RUN APP
# ------------------------------
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = NIDSMain()
    window.show()
    sys.exit(app.exec())
