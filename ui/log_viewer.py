from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLineEdit, QPushButton, QListWidget, QListWidgetItem, QLabel, QCheckBox, QFileDialog
from PyQt6.QtGui import QColor
from PyQt6.QtCore import Qt
import json, csv

class LogViewer(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.parent_window = parent

        self.logs = []  # store all log entries

        self.layout = QVBoxLayout()
        self.setLayout(self.layout)

        # --- Controls: Search + Filters ---
        controls_layout = QHBoxLayout()
        self.search_bar = QLineEdit()
        self.search_bar.setPlaceholderText("Search logs...")
        self.search_bar.textChanged.connect(self.apply_filters)

        self.filter_info = QCheckBox("Info")
        self.filter_info.setChecked(True)
        self.filter_info.stateChanged.connect(self.apply_filters)

        self.filter_warning = QCheckBox("Warning")
        self.filter_warning.setChecked(True)
        self.filter_warning.stateChanged.connect(self.apply_filters)

        self.filter_critical = QCheckBox("Critical")
        self.filter_critical.setChecked(True)
        self.filter_critical.stateChanged.connect(self.apply_filters)

        controls_layout.addWidget(QLabel("Filters:"))
        controls_layout.addWidget(self.filter_info)
        controls_layout.addWidget(self.filter_warning)
        controls_layout.addWidget(self.filter_critical)
        controls_layout.addStretch()
        controls_layout.addWidget(QLabel("Search:"))
        controls_layout.addWidget(self.search_bar)

        self.layout.addLayout(controls_layout)

        # --- Log List ---
        self.log_list = QListWidget()
        self.layout.addWidget(self.log_list)

        # --- Export Buttons ---
        export_layout = QHBoxLayout()
        self.export_txt_btn = QPushButton("Export TXT")
        self.export_txt_btn.clicked.connect(self.export_txt)
        self.export_csv_btn = QPushButton("Export CSV")
        self.export_csv_btn.clicked.connect(self.export_csv)
        self.export_json_btn = QPushButton("Export JSON")
        self.export_json_btn.clicked.connect(self.export_json)
        export_layout.addWidget(self.export_txt_btn)
        export_layout.addWidget(self.export_csv_btn)
        export_layout.addWidget(self.export_json_btn)
        export_layout.addStretch()
        self.layout.addLayout(export_layout)

        # --- Theme defaults ---
        self.theme_colors = {
            "Info": QColor("black"),
            "Warning": QColor("orange"),
            "Critical": QColor("red")
        }

    # -----------------------------
    # Logging
    # -----------------------------
    def add_log(self, log_entry):
        """Add a new log entry."""
        self.logs.append(log_entry)
        self.apply_filters()

    # -----------------------------
    # Filtering
    # -----------------------------
    def apply_filters(self):
        """Filter logs based on search and severity."""
        self.log_list.clear()
        search_text = self.search_bar.text().lower()
        for entry in self.logs:
            level = entry.get("level", "info").capitalize()
            message = entry.get("message", "")
            timestamp = entry.get("time", "")

            # Filter by checkbox
            if level == "Info" and not self.filter_info.isChecked():
                continue
            if level == "Warning" and not self.filter_warning.isChecked():
                continue
            if level == "Critical" and not self.filter_critical.isChecked():
                continue

            # Filter by search text
            if search_text and search_text not in message.lower():
                continue

            item_text = f"[{timestamp}] {message}"
            item = QListWidgetItem(item_text)
            item.setForeground(self.theme_colors.get(level, QColor("black")))
            self.log_list.addItem(item)

    # -----------------------------
    # Theme handling
    # -----------------------------
    def apply_theme(self, theme):
        """Apply current theme colors."""
        self.setStyleSheet(f"background-color: {theme['log_bg']}; color: {theme['log_fg']}")
        self.theme_colors["Info"] = QColor(theme["fg"])
        self.theme_colors["Warning"] = QColor("orange")
        self.theme_colors["Critical"] = QColor("red")
        self.apply_filters()

    # -----------------------------
    # Export functions
    # -----------------------------
    def export_txt(self):
        path, _ = QFileDialog.getSaveFileName(self, "Export Logs as TXT", "", "*.txt")
        if path:
            with open(path, "w") as f:
                for log in self.logs:
                    f.write(f"[{log['time']}] {log['level'].upper()}: {log['message']}\n")

    def export_csv(self):
        path, _ = QFileDialog.getSaveFileName(self, "Export Logs as CSV", "", "*.csv")
        if path:
            with open(path, "w", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=["time", "level", "message"])
                writer.writeheader()
                writer.writerows(self.logs)

    def export_json(self):
        path, _ = QFileDialog.getSaveFileName(self, "Export Logs as JSON", "", "*.json")
        if path:
            with open(path, "w") as f:
                json.dump(self.logs, f, indent=4)
