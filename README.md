# Advanced Python NIDS (Network Intrusion Detection System)

**Advanced Python NIDS** is a lightweight, real-time Network Intrusion Detection System (NIDS) built entirely in **Python**, leveraging **PyQt6** for a modern GUI and **Scapy** for packet sniffing. The system monitors network traffic, detects suspicious behaviors, and provides detailed logs, alerts, and charts to help network administrators or security analysts identify potential threats quickly.

---

## Table of Contents

- [Features](#features)
- [Architecture](#architecture)
- [Installation](#installation)
- [Usage](#usage)
- [Configuration](#configuration)
- [Detection Rules](#detection-rules)
- [Advanced Options](#advanced-options)
- [Troubleshooting](#troubleshooting)
- [Extending the NIDS](#extending-the-nids)
- [Contributing](#contributing)
- [License](#license)

---

## Features

- **Real-Time Packet Sniffing**
  - Captures TCP, UDP, and IP traffic on your network interface.
- **Detection Capabilities**
  - **Port Scan Detection:** Identifies hosts attempting to probe multiple ports within a short period.
  - **SYN Flood Detection:** Detects excessive SYN packets indicative of DoS attacks.
  - **Blacklist Detection:** Flags traffic from known malicious IPs.
  - **Custom Rule-Based Alerts:** Easily define protocol-specific rules (e.g., suspicious DNS traffic, outbound SSH connections).
- **Graphical User Interface**
  - Logs panel to track all captured packets.
  - Alerts panel to display detected threats.
  - Real-time charts to visualize traffic patterns.
- **Themes**
  - Switch between dark and light modes with a single click.
- **Modular Design**
  - Easily extendable detectors or UI components.
- **Safe Storage**
  - Option to save captured packets for offline analysis.

---

## Architecture

The NIDS is structured in a modular way:

1. ``
   - Entry point of the application.
   - Handles the GUI and threading for packet sniffing and processing.
2. ``
   - Core logic for capturing and processing network packets.
   - Queues packets for analysis by detectors.
3. ``
   - Contains algorithms for detecting threats:
     - Port Scans
     - SYN Floods
     - Blacklisted IPs
     - Custom rules
4. ``
   - GUI components for logs, alerts, and charts:
     - `log_viewer.py`
     - `alerts_window.py`
     - `charts.py`
5. `` *(optional)*
   - Provides options to export logs and alerts in multiple formats.

---

## Installation

1. **Clone the repository**

```bash
git clone <repo_url>
cd nids-pyqt6
```

2. **Install dependencies**

```bash
python3 -m pip install -r requirements.txt
```

3. **Run the NIDS**

> Root privileges are often required to capture packets.

```bash
sudo python3 main.py
```

---

## Usage

### Basic Workflow

1. Launch the application.
2. Click **START** to begin sniffing network traffic.
3. View real-time logs in the **Logs** panel.
4. Observe alerts in the **Alerts** panel when suspicious traffic is detected.
5. Visualize traffic statistics in the **Charts** panel.
6. Click **STOP** to end sniffing.

### Theme Switching

- Click **TOGGLE THEME** to switch between light and dark modes.

### Example Alerts

- **Blacklisted IP detected:** Alerts when traffic originates from an IP in the blacklist.
- **Port Scan detected:** Triggered when multiple ports are probed by the same source in a short interval.
- **SYN Flood detected:** Triggered when excessive SYN packets are observed from a single source.
- **Custom Rule Triggered:** Example: Detect DNS over TCP or outbound SSH connections.

---

## Configuration

Configuration options are available directly in `main.py`:

- `` – Add IP addresses to block/alert.
- `` – Define custom detection rules:
  ```python
  RULES = [
      {"name": "DNS Over TCP", "proto": "TCP", "dport": 53, "alert": "Suspicious DNS over TCP"},
      {"name": "Outbound SSH", "proto": "TCP", "dport": 22, "alert": "SSH connection detected"},
  ]
  ```
- **Detection thresholds**
  - `PORT_SCAN_THRESHOLD`: Number of ports to trigger port scan detection.
  - `SYN_FLOOD_THRESHOLD`: Number of SYN packets to trigger flood detection.
  - `TIME_WINDOW`: Time window in seconds for counting port scans/SYN floods.

---

## Detection Rules

The system uses multiple detection methods:

1. **Port Scan Detection**
   - Detects hosts scanning multiple ports within `TIME_WINDOW`.
2. **SYN Flood Detection**
   - Detects high-frequency SYN packets from a single source.
3. **Blacklist Detection**
   - Flags traffic from known malicious IPs.
4. **Custom Rules**
   - Protocol and port-based alerting for suspicious patterns.

> Rules are easily extended in `detectors.py`.

---

## Advanced Options

- **Export Logs:** Optionally save logs and alerts for offline analysis.
- **Extend Detectors:** Add new detection algorithms in `detectors.py`.
- **Multiple Interfaces:** Capture traffic from different network interfaces.
- **Threaded Processing:** Uses Python threads to handle real-time traffic without freezing the GUI.

---

## Troubleshooting

1. **Segmentation Fault / Qt Errors**
   - Ensure PyQt6 and Scapy are installed correctly.
   - Run the app without sudo first; use sudo only if raw packet capture requires it.
2. **Permissions**
   - Root privileges are often required for network sniffing.
   - Use `sudo setcap cap_net_raw,cap_net_admin+eip $(which python3)` on Linux if needed.
3. **Matplotlib Warnings**
   - Update your `matplotlibrc` if seeing warnings related to axes3d or SVG.

---

## Extending the NIDS

This project is modular and ready for extension:

- **Add new detectors:** Implement in `detectors.py`.
- **Enhance GUI:** Modify `ui/` components to add charts, filters, or interactive features.
- **Network Alerts:** Integrate with email or Slack notifications.
- **Save PCAP:** Write captured traffic to `.pcap` files for offline analysis.

---

## Contributing

1. Fork the repository.
2. Create a new branch: `git checkout -b feature/YourFeature`.
3. Commit your changes: `git commit -am 'Add new feature'`.
4. Push the branch: `git push origin feature/YourFeature`.
5. Open a Pull Request for review.

---

## License

This project is licensed under the **MIT License**.

```
```
