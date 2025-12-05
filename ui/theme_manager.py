from PyQt6.QtGui import QPalette, QColor
from PyQt6.QtWidgets import QApplication

class ThemeManager:
    """
    Manages application themes and allows dynamic switching.
    """

    def __init__(self):
        # Default theme
        self.current_theme = "dark_cyber"

    def apply_theme(self, window):
        """
        Apply the current theme to a QMainWindow or QWidget.
        """
        if self.current_theme == "dark_cyber":
            self._apply_dark_cyber(window)
        elif self.current_theme == "light_modern":
            self._apply_light_modern(window)
        # Add more themes here as needed

    def switch_theme(self, window, theme_name):
        """
        Switch to a new theme and apply it immediately.
        """
        self.current_theme = theme_name
        self.apply_theme(window)

    def _apply_dark_cyber(self, window):
        """
        Dark cyber theme: black/charcoal background, neon green text
        """
        palette = QPalette()
        palette.setColor(QPalette.ColorRole.Window, QColor("#111111"))
        palette.setColor(QPalette.ColorRole.WindowText, QColor("#00FF00"))
        palette.setColor(QPalette.ColorRole.Base, QColor("#111111"))
        palette.setColor(QPalette.ColorRole.AlternateBase, QColor("#222222"))
        palette.setColor(QPalette.ColorRole.ToolTipBase, QColor("#00FF00"))
        palette.setColor(QPalette.ColorRole.ToolTipText, QColor("#00FF00"))
        palette.setColor(QPalette.ColorRole.Text, QColor("#00FF00"))
        palette.setColor(QPalette.ColorRole.Button, QColor("#111111"))
        palette.setColor(QPalette.ColorRole.ButtonText, QColor("#00FF00"))
        palette.setColor(QPalette.ColorRole.Highlight, QColor("#00FF00"))
        palette.setColor(QPalette.ColorRole.HighlightedText, QColor("#111111"))

        window.setPalette(palette)
        window.setStyleSheet("""
            QFrame { background-color: #111111; }
            QLabel { color: #00FF00; font-family: Courier; }
            QPushButton { color: #0f0; background-color: #111; border: none; }
            QPushButton:hover { background-color: #222; }
        """)

    def _apply_light_modern(self, window):
        """
        Light modern theme: white background with blue accents
        """
        palette = QPalette()
        palette.setColor(QPalette.ColorRole.Window, QColor("#FFFFFF"))
        palette.setColor(QPalette.ColorRole.WindowText, QColor("#000000"))
        palette.setColor(QPalette.ColorRole.Base, QColor("#FFFFFF"))
        palette.setColor(QPalette.ColorRole.AlternateBase, QColor("#F0F0F0"))
        palette.setColor(QPalette.ColorRole.ToolTipBase, QColor("#000000"))
        palette.setColor(QPalette.ColorRole.ToolTipText, QColor("#000000"))
        palette.setColor(QPalette.ColorRole.Text, QColor("#000000"))
        palette.setColor(QPalette.ColorRole.Button, QColor("#FFFFFF"))
        palette.setColor(QPalette.ColorRole.ButtonText, QColor("#0000FF"))
        palette.setColor(QPalette.ColorRole.Highlight, QColor("#0000FF"))
        palette.setColor(QPalette.ColorRole.HighlightedText, QColor("#FFFFFF"))

        window.setPalette(palette)
        window.setStyleSheet("""
            QFrame { background-color: #FFFFFF; }
            QLabel { color: #000000; font-family: Arial; }
            QPushButton { color: #0000FF; background-color: #FFF; border: 1px solid #0000FF; }
            QPushButton:hover { background-color: #E0E0FF; }
        """)
