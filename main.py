import sys

from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QFrame,
    QLabel,
    QPushButton,
    QDialog
)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Noetic Margins")
        self.resize(1200, 800)

        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)

        self.main_layout = QHBoxLayout(self.central_widget)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)

        self.sidebar = QFrame()
        self.sidebar.setFixedWidth(250)
        self.sidebar.setStyleSheet("background-color: #031D30;")

        self.sidebar_layout = QVBoxLayout(self.sidebar)
        self.sidebar_layout.setContentsMargins(16, 24, 16, 16)
        self.sidebar_layout.setSpacing(12)

        self.brand_label = QLabel(
            '<span style="color: #00D9EF; font-weight: bold;">NOETIC</span> '
            '<span style="color: #F2F4F5; font-style: italic;">Margins</span>'
        )

        self.brand_label.setStyleSheet("""
            font-size: 20px;
        """)

        self.sidebar_layout.addWidget(self.brand_label)
        self.add_paper_button = QPushButton("+ Add Paper")
        self.add_paper_button.setMinimumHeight(42)

        self.add_paper_button.setStyleSheet("""
            QPushButton {
                background-color: #00D9EF;
                color: #031D30;
                font-size: 15px;
                font-weight: bold;
                border: none;
                border-radius: 6px;
            }

            QPushButton:hover {
                background-color: #45E7F7;
            }

            QPushButton:pressed {
                background-color: #00B8CC;
            }
        """)

        self.add_paper_button.clicked.connect(self.open_add_paper_dialog)
        self.sidebar_layout.addWidget(self.add_paper_button)        
        self.sidebar_layout.addStretch()

        self.main_layout.addWidget(self.sidebar)

        self.workspace = QFrame()
        self.workspace.setStyleSheet("background-color: #F2F4F5;")

        self.main_layout.addWidget(self.workspace, 1)

    def open_add_paper_dialog(self):
        dialog = QDialog(self)
        dialog.setWindowTitle("Add Paper")
        dialog.resize(600, 500)

        dialog.exec()

if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())