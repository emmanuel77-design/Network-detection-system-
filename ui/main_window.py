from PyQt6.QtWidgets import (
    QWidget, QMainWindow, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QStackedLayout, QFrame
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
import pyqtgraph as pg

# Import panels (to be implemented in separate files)
from ui.log_viewer import LogViewer
from ui.alerts_window import AlertsWindow
from ui.theme_manager import ThemeManager
from nids.sniffer import Sniffer


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Advanced Python NIDS")
        self.setGeometry(100, 100, 1200, 700)

        # --------------------------
        # Theme Manager
        # --------------------------
        self.theme_manager = ThemeManager()
        self.theme_manager.apply_theme(self)

        # --------------------------
        # Main Widget & Layout
        # --------------------------
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        main_layout = QHBoxLayout()
        main_widget.setLayout(main_layout)

        # --------------------------
        # Left Sidebar
        # --------------------------
        sidebar = QFrame()
        sidebar.setFixedWidth(200)
        sidebar_layout = QVBoxLayout()
        sidebar.setLayout(sidebar_layout)
        sidebar.setStyleSheet("background-color: #111;")

        # Buttons
        self.dashboard_btn = QPushButton("Dashboard")
        self.logs_btn = QPushButton("Logs")
        self.alerts_btn = QPushButton("Alerts")
        self.settings_btn = QPushButton("Settings")

        for btn in [self.dashboard_btn, self.logs_btn, self.alerts_btn, self.settings_btn]:
            btn.setFont(QFont("Courier", 12))
            btn.setStyleSheet("""
                QPushButton {
                    color: #0f0;
                    background-color: #111;
                    border: none;
                    padding: 12px;
                    text-align: left;
                }
                QPushButton:hover {
                    background-color: #222;
                }
            """)
            sidebar_layout.addWidget(btn)

        sidebar_layout.addStretch()
        main_layout.addWidget(sidebar)

        # --------------------------
        # Stacked Layout for Panels
        # --------------------------
        self.stacked_layout = QStackedLayout()

        # Dashboard Panel
        self.dashboard_panel = QWidget()
        dash_layout = QVBoxLayout()
        self.dashboard_panel.setLayout(dash_layout)

        # Protocol Chart
        self.chart_widget = pg.PlotWidget(title="Protocol Frequency")
        self.chart_widget.setBackground("#111")
        self.chart_widget.showGrid(x=True, y=True, alpha=0.3)
        self.chart_widget.addLegend()
        dash_layout.addWidget(self.chart_widget)

        # Start/Stop Buttons
        btn_layout = QHBoxLayout()
        self.start_btn = QPushButton("START")
        self.stop_btn = QPushButton("STOP")
        for b in [self.start_btn, self.stop_btn]:
            b.setFont(QFont("Courier", 12))
            b.setStyleSheet("background-color: #0f0; color: #111; padding: 8px;")
        btn_layout.addWidget(self.start_btn)
        btn_layout.addWidget(self.stop_btn)
        dash_layout.addLayout(btn_layout)

        # Logs Panel
        self.logs_panel = LogViewer()

        # Alerts Panel
        self.alerts_panel = AlertsWindow()

        # Settings Panel
        self.settings_panel = QWidget()
        settings_layout = QVBoxLayout()
        self.settings_panel.setLayout(settings_layout)
        settings_layout.addWidget(QLabel("Settings Panel - Theme & Filters Coming Soon"))

        # Add panels to stacked layout
        self.stacked_layout.addWidget(self.dashboard_panel)
        self.stacked_layout.addWidget(self.logs_panel)
        self.stacked_layout.addWidget(self.alerts_panel)
        self.stacked_layout.addWidget(self.settings_panel)

        # Container for stacked layout
        stacked_container = QFrame()
        stacked_container.setLayout(self.stacked_layout)
        main_layout.addWidget(stacked_container)

        # --------------------------
        # Connect Buttons
        # --------------------------
        self.dashboard_btn.clicked.connect(lambda: self.stacked_layout.setCurrentWidget(self.dashboard_panel))
        self.logs_btn.clicked.connect(lambda: self.stacked_layout.setCurrentWidget(self.logs_panel))
        self.alerts_btn.clicked.connect(lambda: self.stacked_layout.setCurrentWidget(self.alerts_panel))
        self.settings_btn.clicked.connect(lambda: self.stacked_layout.setCurrentWidget(self.settings_panel))

        # --------------------------
        # Sniffer
        # --------------------------
        self.sniffer = Sniffer(self.logs_panel, self.alerts_panel, self.chart_widget)
        self.start_btn.clicked.connect(self.sniffer.start)
        self.stop_btn.clicked.connect(self.sniffer.stop)
