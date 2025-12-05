from PyQt6.QtWidgets import QWidget, QVBoxLayout
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from collections import Counter

class ChartsWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.parent_ref = parent
        self.data_counter = Counter()

        self.layout = QVBoxLayout()
        self.setLayout(self.layout)

        # Matplotlib figure
        self.fig = Figure(figsize=(5, 3))
        self.canvas = FigureCanvas(self.fig)
        self.layout.addWidget(self.canvas)
        self.ax = self.fig.add_subplot(111)
        self.ax.set_title("Protocol Frequency")
        self.canvas.draw()

    def apply_theme(self, theme):
        """Apply theme colors to the chart."""
        self.fig.patch.set_facecolor(theme["bg"])
        self.ax.set_facecolor(theme["bg"])
        self.ax.tick_params(colors=theme["fg"])
        self.ax.yaxis.label.set_color(theme["fg"])
        self.ax.xaxis.label.set_color(theme["fg"])
        self.ax.title.set_color(theme["fg"])
        self.update_chart()

    def update_chart(self, pkt=None):
        """Update counters and redraw chart."""
        if pkt:
            if pkt.haslayer("TCP"):
                self.data_counter["TCP"] += 1
            elif pkt.haslayer("UDP"):
                self.data_counter["UDP"] += 1
            else:
                self.data_counter["Other"] += 1

        self.ax.clear()
        self.ax.bar(self.data_counter.keys(), self.data_counter.values(), color="#1f77b4")
        # Theme colors
        theme = self.parent_ref.current_theme if self.parent_ref else {"bg": "#1e1e1e", "fg": "#ffffff"}
        self.ax.set_facecolor(theme["bg"])
        self.ax.tick_params(colors=theme["fg"])
        self.ax.set_title("Protocol Frequency", color=theme["fg"])
        self.canvas.draw()
