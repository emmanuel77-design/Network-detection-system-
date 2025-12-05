from PyQt6.QtWidgets import QWidget, QVBoxLayout, QTableWidget, QTableWidgetItem
from PyQt6.QtGui import QColor

class AlertsWindow(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.parent_window = parent

        self.layout = QVBoxLayout()
        self.setLayout(self.layout)

        self.table = QTableWidget()
        self.table.setColumnCount(3)
        self.table.setHorizontalHeaderLabels(["Time", "Message", "Severity"])
        self.layout.addWidget(self.table)

        self.alerts = []

    # -----------------------------
    # Add Alert
    # -----------------------------
    def add_alert(self, alert_entry):
        """Add an alert to the table."""
        self.alerts.append(alert_entry)
        row_pos = self.table.rowCount()
        self.table.insertRow(row_pos)

        time_item = QTableWidgetItem(alert_entry.get("time", ""))
        msg_item = QTableWidgetItem(alert_entry.get("message", ""))
        level = alert_entry.get("level", "info").capitalize()
        level_item = QTableWidgetItem(level)

        # Color code
        color_map = {
            "Info": QColor("black"),
            "Warning": QColor("orange"),
            "Critical": QColor("red")
        }
        for item in [time_item, msg_item, level_item]:
            item.setForeground(color_map.get(level, QColor("black")))

        self.table.setItem(row_pos, 0, time_item)
        self.table.setItem(row_pos, 1, msg_item)
        self.table.setItem(row_pos, 2, level_item)
        self.table.scrollToBottom()

    # -----------------------------
    # Theme handling
    # -----------------------------
    def apply_theme(self, theme):
        self.setStyleSheet(f"background-color: {theme['log_bg']}; color: {theme['log_fg']}")
        # Update colors of existing alerts
        for row in range(self.table.rowCount()):
            level_item = self.table.item(row, 2)
            if level_item:
                level = level_item.text()
                color_map = {
                    "Info": QColor(theme["fg"]),
                    "Warning": QColor("orange"),
                    "Critical": QColor("red")
                }
                for col in range(3):
                    item = self.table.item(row, col)
                    if item:
                        item.setForeground(color_map.get(level, QColor("black")))
