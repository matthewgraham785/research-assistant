import sys
from datetime import datetime
from tkinter import dialog

from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QFrame,
    QLabel,
    QPushButton,
    QDialog,
    QFormLayout,
    QLineEdit,
    QSpinBox,
    QComboBox,
    QFileDialog,
    QTextEdit,
    QDialogButtonBox,
    QMessageBox
)

from paper_library import (
    normalize_doi,
    clean_pdf_path,
    load_papers,
    save_papers,
    find_duplicate_paper,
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

    def confirm_duplicate(self, dialog, papers, new_paper):

        duplicate, match_type = find_duplicate_paper(
            papers,
            new_paper
        )

        if duplicate is None:
            return True

        if match_type == "doi":
            reason = "matching DOI"
        else:
            reason = "matching title and publication year"

        answer = QMessageBox.question(
            dialog,
            "Possible Duplicate",
            f"A paper with a {reason} already exists:\n\n"
            f"{duplicate['title']}\n"
            f"{duplicate['author']}\n\n"
            "Do you want to add this paper anyway?",
            QMessageBox.StandardButton.Yes |
            QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )

        return answer == QMessageBox.StandardButton.Yes

    def open_add_paper_dialog(self):
        dialog = QDialog(self)
        dialog.setWindowTitle("Add Paper")
        dialog.resize(600, 500)
        form_layout = QFormLayout(dialog)
        form_layout.setContentsMargins(24, 24, 24, 24)
        form_layout.setSpacing(16)

        title_input = QLineEdit()
        author_input = QLineEdit()
        year_input = QSpinBox()
        year_input.setRange(1000, datetime.now().year + 1)
        year_input.setValue(datetime.now().year)     
        doi_input = QLineEdit()
        source_url_input = QLineEdit()
        tags_input = QLineEdit()
        status_input = QComboBox()
        status_input.addItem("To Read", "to read")
        status_input.addItem("Reading", "reading")
        status_input.addItem("Completed", "read")

        def browse_pdf():
            file_path, _ = QFileDialog.getOpenFileName(
                dialog,
                "Select a PDF File",
                "",
                "PDF Files (*.pdf)"
            )

            if file_path:
                pdf_input.setText(file_path)

        pdf_input = QLineEdit()
        pdf_input.setPlaceholderText("Select a PDF file (optional)")

        browse_button = QPushButton("Browse...")

        pdf_layout = QHBoxLayout()
        pdf_layout.addWidget(pdf_input, 1)
        pdf_layout.addWidget(browse_button)

        browse_button.clicked.connect(browse_pdf)

        notes_input = QTextEdit()
        notes_input.setPlaceholderText("Enter personal notes (optional)")
        notes_input.setMinimumHeight(100)
        notes_input.setAcceptRichText(False)
        notes_input.setTabChangesFocus(True)

        title_input.setPlaceholderText("Enter paper title")
        author_input.setPlaceholderText("Enter author name")
        doi_input.setPlaceholderText("Optional DOI")
        source_url_input.setPlaceholderText("Optional source URL")
        tags_input.setPlaceholderText("Separate tags with commas")

        form_layout.addRow("Title:", title_input)
        form_layout.addRow("Author:", author_input)
        form_layout.addRow("Publication Year:", year_input)
        form_layout.addRow("DOI:", doi_input)
        form_layout.addRow("Source URL:", source_url_input)
        form_layout.addRow("Tags:", tags_input)
        form_layout.addRow("Reading Status:", status_input)
        form_layout.addRow("PDF File:", pdf_layout)
        form_layout.addRow("Personal Notes:", notes_input)

        button_box = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Save
            | QDialogButtonBox.StandardButton.Cancel
        )

        save_button = button_box.button(
            QDialogButtonBox.StandardButton.Save
        )

        save_button.setText("Save Paper")

        form_layout.addRow(button_box)

        def validate_form():
            if not title_input.text().strip():
                QMessageBox.warning(
                    dialog,
                    "Missing Title",
                    "Please enter a paper title."
                )
                title_input.setFocus()
                return

            if not author_input.text().strip():
                QMessageBox.warning(
                    dialog,
                    "Missing Author",
                    "Please enter the author's name."
                )
                author_input.setFocus()
                return

            tag_text = tags_input.text().strip()
            tags = []

            for tag in tag_text.split(","):
                cleaned_tag = tag.strip()

                if cleaned_tag:
                    tags.append(cleaned_tag)

            new_paper = {
                "title": title_input.text().strip(),
                "author": author_input.text().strip(),
                "publication_year": year_input.value(),
                "date_added": datetime.now().date().isoformat(),
                "tags": tags,
                "status": status_input.currentData(),
                "notes": notes_input.toPlainText().strip(),
                "pdf_path": clean_pdf_path(pdf_input.text()),
                "doi": normalize_doi(doi_input.text()),
                "source_url": source_url_input.text().strip()
            }

            try:
                papers = load_papers()

                if not self.confirm_duplicate(dialog, papers, new_paper):
                    return

                papers.append(new_paper)
                save_papers(papers)

            except (OSError, ValueError) as error:
                QMessageBox.critical(
                    dialog,
                    "Unable to Save Paper",
                    f"The paper could not be saved.\n\n{error}"
                )
                return

            QMessageBox.information(
                dialog,
                "Paper Saved",
                "Your paper has been added to the library."
            )

            dialog.accept()

        button_box.accepted.connect(validate_form)
        button_box.rejected.connect(dialog.reject)

        dialog.exec()
        dialog.deleteLater()

if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())