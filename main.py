import sys
from datetime import datetime
from PySide6.QtCore import Qt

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
    QMessageBox,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QAbstractItemView,
    QTabWidget,
    QScrollArea,
    QStackedWidget,
)

from paper_library import (
    normalize_doi,
    clean_pdf_path,
    load_papers,
    save_papers,
    find_duplicate_paper,
    get_paper_tags,
    DISCOVERY_QUESTIONS,
    READING_QUESTIONS,
    REVIEW_QUESTIONS,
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
        self.workspace_layout = QVBoxLayout(self.workspace)
        self.workspace_layout.setContentsMargins(24, 24, 24, 24)
        self.workspace_layout.setSpacing(16)

        self.library_heading = QLabel("My Library")
        self.library_heading.setStyleSheet("""
            font-size: 24px;
            font-weight: bold;
            color: #031D30;
        """)

        self.workspace_layout.addWidget(self.library_heading)

        self.library_table = QTableWidget()
        self.library_table.setColumnCount(4)

        self.library_table.setStyleSheet("""
            QTableWidget {
                background-color: #FFFFFF;
                color: #05090D;
                border: 1px solid #BEC4C9;
                gridline-color: #BEC4C9;
                font-size: 14px;
            }

            QHeaderView::section {
                background-color: #031D30;
                color: #F2F4F5;
                padding: 10px;
                border: none;
                font-weight: bold;
            }

            QTableWidget::item:selected {
                background-color: #00D9EF;
                color: #05090D;
            }
        """)

        self.library_table.setHorizontalHeaderLabels([
            "Title",
            "Author",
            "Year",
            "Status"
        ])

        self.library_table.verticalHeader().setVisible(False)

        self.library_table.setSelectionBehavior(
            QAbstractItemView.SelectionBehavior.SelectRows
        )

        self.library_table.setEditTriggers(
            QAbstractItemView.EditTrigger.NoEditTriggers
        )

        header = self.library_table.horizontalHeader()

        header.setSectionResizeMode(
            0, QHeaderView.ResizeMode.Stretch
        )

        header.setSectionResizeMode(
            1, QHeaderView.ResizeMode.Stretch
        )

        header.setSectionResizeMode(
            2, QHeaderView.ResizeMode.ResizeToContents
        )

        header.setSectionResizeMode(
            3, QHeaderView.ResizeMode.Fixed
        )
        self.library_table.ensurePolished()
        status_width = self.library_table.fontMetrics().horizontalAdvance(
            "Completed"
        ) + 32

        self.library_table.setColumnWidth(3, status_width)

        self.library_table.cellDoubleClicked.connect(
            self.open_paper_details
        )
        self.workspace_layout.addWidget(self.library_table)

        self.main_layout.addWidget(self.workspace, 1)
        self.refresh_library()

    def refresh_library(self):
        try:
            papers = load_papers()
        except (OSError, ValueError) as error:
            QMessageBox.critical(
                self,
                "Unable to Load Library",
                f"The library could not be loaded.\n\n{error}"
            )
            return
        self.papers = papers
        self.library_table.setRowCount(len(papers))

        status_labels = {
            "to read": "To Read",
            "reading": "Reading",
            "read": "Completed"
        }

        for row, paper in enumerate(papers):
            title = paper.get("title", "")
            author = paper.get("author", "")
            year = str(paper.get("publication_year", ""))
            status = paper.get("status", "")
            status_label = status_labels.get(status, status)

            self.library_table.setItem(
                row, 0, QTableWidgetItem(title)
            )
            self.library_table.setItem(
                row, 1, QTableWidgetItem(author)
            )
            self.library_table.setItem(
                row, 2, QTableWidgetItem(year)
            )
            self.library_table.setItem(
                row, 3, QTableWidgetItem(status_label)
            )

    def create_overview_tab(self, paper):
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)

        content = QWidget()
        layout = QVBoxLayout(content)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(16)

        form = QFormLayout()
        form.setSpacing(12)

        tags = get_paper_tags(paper)

        fields = [
            ("Publication Year", paper.get("publication_year")),
            ("Date Added", paper.get("date_added")),
            ("DOI", paper.get("doi")),
            ("Source URL", paper.get("source_url")),
            ("Tags", ", ".join(tags)),
            ("PDF Path", paper.get("pdf_path")),
        ]

        for label, value in fields:
            value_label = QLabel(str(value or "Not provided"))
            value_label.setTextFormat(Qt.TextFormat.PlainText)
            value_label.setWordWrap(True)
            value_label.setTextInteractionFlags(
                Qt.TextInteractionFlag.TextSelectableByMouse
            )

            form.addRow(f"{label}:", value_label)

        layout.addLayout(form)

        notes_heading = QLabel("Personal Notes")
        notes_heading.setStyleSheet("""
            font-size: 16px;
            font-weight: bold;
        """)

        layout.addWidget(notes_heading)

        notes = QLabel(paper.get("notes") or "No notes yet.")
        notes.setTextFormat(Qt.TextFormat.PlainText)
        notes.setWordWrap(True)
        notes.setTextInteractionFlags(
            Qt.TextInteractionFlag.TextSelectableByMouse
        )

        layout.addWidget(notes)
        layout.addStretch()

        scroll_area.setWidget(content)

        return scroll_area

    def create_response_tab(self, paper, row, questions, numbered=False):
        stack = QStackedWidget()

        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)

        content = QWidget()
        layout = QVBoxLayout(content)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(16)

        answer_labels = {}

        for number, (field_key, question) in enumerate(questions, start=1):
            question_text = question.strip()

            if numbered:
                question_text = f"{number}. {question_text}"

            question_label = QLabel(question_text)
            question_label.setWordWrap(True)

            question_label.setStyleSheet("""
                font-size: 16px;
                font-weight: bold;
            """)

            layout.addWidget(question_label)

            answer = paper.get(field_key) or "Not answered yet."

            answer_label = QLabel(answer)
            answer_label.setTextFormat(Qt.TextFormat.PlainText)
            answer_label.setWordWrap(True)

            answer_label.setTextInteractionFlags(
                Qt.TextInteractionFlag.TextSelectableByMouse
            )

            layout.addWidget(answer_label)
            answer_labels[field_key] = answer_label

        edit_button = QPushButton("Edit Responses")
        layout.addWidget(edit_button)

        layout.addStretch()

        scroll_area.setWidget(content)
        stack.addWidget(scroll_area)

        edit_page = QWidget()
        page_layout = QVBoxLayout(edit_page)

        edit_scroll = QScrollArea()
        edit_scroll.setWidgetResizable(True)

        edit_content = QWidget()
        edit_layout = QVBoxLayout(edit_content)
        edit_layout.setContentsMargins(20, 20, 20, 20)
        edit_layout.setSpacing(12)

        answer_inputs = {}

        for number, (field_key, question) in enumerate(questions, start=1):
            question_text = question.strip()

            if numbered:
                question_text = f"{number}. {question_text}"

            question_label = QLabel(question_text)
            question_label.setWordWrap(True)

            question_label.setStyleSheet("""
                font-size: 15px;
                font-weight: bold;
            """)

            edit_layout.addWidget(question_label)

            answer_input = QTextEdit()
            answer_input.setAcceptRichText(False)
            answer_input.setTabChangesFocus(True)
            answer_input.setFixedHeight(100)
            answer_input.setPlaceholderText("Enter your response...")

            edit_layout.addWidget(answer_input)

            answer_inputs[field_key] = answer_input

        edit_layout.addStretch()

        edit_scroll.setWidget(edit_content)
        page_layout.addWidget(edit_scroll)

        button_layout = QHBoxLayout()

        save_button = QPushButton("Save Responses")
        cancel_button = QPushButton("Cancel")

        button_layout.addStretch()
        button_layout.addWidget(cancel_button)
        button_layout.addWidget(save_button)

        page_layout.addLayout(button_layout)

        stack.addWidget(edit_page)

        def start_editing():
            for field_key, answer_input in answer_inputs.items():
                answer_input.setPlainText(
                    paper.get(field_key) or ""
                )

            stack.setCurrentIndex(1)
            edit_scroll.verticalScrollBar().setValue(0)
            next(iter(answer_inputs.values())).setFocus()

        def cancel_editing():
            stack.setCurrentIndex(0)

        def save_responses():
            updated_paper = paper.copy()

            for field_key, answer_input in answer_inputs.items():
                updated_paper[field_key] = (
                    answer_input.toPlainText().strip()
                )

            try:
                papers = load_papers()

                if row >= len(papers) or papers[row] != paper:
                    QMessageBox.warning(
                        stack,
                        "Library Changed",
                        "This paper has changed since it was opened. "
                        "Your responses have not been saved."
                    )
                    return

                papers[row] = updated_paper
                save_papers(papers)

            except (OSError, ValueError) as error:
                QMessageBox.critical(
                    stack,
                    "Unable to Save Responses",
                    f"Your responses could not be saved.\n\n{error}"
                )
                return

            paper.update(updated_paper)

            for field_key, answer_label in answer_labels.items():
                answer_label.setText(
                    paper.get(field_key) or "Not answered yet."
                )

            stack.setCurrentIndex(0)

            QMessageBox.information(
                stack,
                "Responses Saved",
                "Your responses have been saved."
            )

        edit_button.clicked.connect(start_editing)
        save_button.clicked.connect(save_responses)
        cancel_button.clicked.connect(cancel_editing)

        return stack

    def create_journal_tab(self, paper, row):
        tab = QWidget()
        tab_layout = QVBoxLayout(tab)

        add_entry_button = QPushButton("+ Add Journal Entry")
        add_entry_button.setMinimumHeight(38)

        tab_layout.addWidget(add_entry_button)

        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)

        tab_layout.addWidget(scroll_area)

        def refresh_journal():
            content = self.create_journal_content(paper)
            scroll_area.setWidget(content)
            scroll_area.verticalScrollBar().setValue(0)

        def add_entry():
            result = self.open_journal_entry_dialog(tab, row)

            if result == QDialog.DialogCode.Accepted:
                refresh_journal()

        add_entry_button.clicked.connect(add_entry)

        refresh_journal()

        return tab

    def create_journal_content(self, paper):
        content = QWidget()
        layout = QVBoxLayout(content)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(12)

        journal = paper.get("reading_journal", [])

        if not journal:
            empty_label = QLabel("No journal entries yet.")
            layout.addWidget(empty_label)

        for number, entry in reversed(list(enumerate(journal, start=1))):
            timestamp = entry.get("timestamp", "Unknown")
            timestamp = timestamp.replace("T", " ")

            entry_heading = QLabel(
                f"Entry {number} - {timestamp}"
            )

            entry_heading.setStyleSheet("""
                font-size: 17px;
                font-weight: bold;
            """)

            layout.addWidget(entry_heading)

            for field_key, question in READING_QUESTIONS:
                answer = entry.get(field_key, "")

                if not answer:
                    continue

                field_name = field_key.replace("_", " ").title()

                field_label = QLabel(field_name)
                field_label.setStyleSheet("font-weight: bold;")

                layout.addWidget(field_label)

                answer_label = QLabel(answer)
                answer_label.setTextFormat(Qt.TextFormat.PlainText)
                answer_label.setWordWrap(True)

                answer_label.setTextInteractionFlags(
                    Qt.TextInteractionFlag.TextSelectableByMouse
                )

                layout.addWidget(answer_label)

            separator = QFrame()
            separator.setFrameShape(QFrame.Shape.HLine)
            layout.addWidget(separator)

        layout.addStretch()

        return content

    def open_journal_entry_dialog(self, parent, row):
        paper = self.papers[row]

        dialog = QDialog(parent)
        dialog.setWindowTitle("Add Journal Entry")
        dialog.resize(650, 650)

        layout = QVBoxLayout(dialog)

        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)

        content = QWidget()
        form_layout = QVBoxLayout(content)
        form_layout.setContentsMargins(16, 16, 16, 16)
        form_layout.setSpacing(12)

        answer_inputs = {}

        for field_key, question in READING_QUESTIONS:
            question_label = QLabel(question.strip())
            question_label.setWordWrap(True)

            question_label.setStyleSheet("""
                font-size: 15px;
                font-weight: bold;
            """)

            form_layout.addWidget(question_label)

            answer_input = QTextEdit()
            answer_input.setAcceptRichText(False)
            answer_input.setTabChangesFocus(True)
            answer_input.setFixedHeight(100)
            answer_input.setPlaceholderText("Enter your response...")

            form_layout.addWidget(answer_input)

            answer_inputs[field_key] = answer_input

        scroll_area.setWidget(content)
        layout.addWidget(scroll_area)

        button_box = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Save
            | QDialogButtonBox.StandardButton.Cancel
        )

        save_button = button_box.button(
            QDialogButtonBox.StandardButton.Save
        )

        save_button.setText("Save Entry")

        def save_entry():
            entry = {}

            for field_key, answer_input in answer_inputs.items():
                answer = answer_input.toPlainText().strip()

                if answer:
                    entry[field_key] = answer

            if not entry:
                QMessageBox.warning(
                    dialog,
                    "Empty Journal Entry",
                    "Please answer at least one question."
                )
                return

            entry["timestamp"] = datetime.now().isoformat(
                timespec="seconds"
            )

            updated_paper = paper.copy()
            journal = paper.get("reading_journal", []).copy()

            journal.append(entry)
            updated_paper["reading_journal"] = journal

            try:
                papers = load_papers()

                if row >= len(papers) or papers[row] != paper:
                    QMessageBox.warning(
                        dialog,
                        "Library Changed",
                        "This paper has changed since it was opened. "
                        "Your journal entry has not been saved."
                    )
                    return

                papers[row] = updated_paper
                save_papers(papers)

            except (OSError, ValueError) as error:
                QMessageBox.critical(
                    dialog,
                    "Unable to Save Entry",
                    f"Your entry could not be saved.\n\n{error}"
                )
                return

            paper.update(updated_paper)

            QMessageBox.information(
                dialog,
                "Entry Saved",
                "Your journal entry has been saved."
            )

            dialog.accept()

        button_box.accepted.connect(save_entry)
        button_box.rejected.connect(dialog.reject)

        layout.addWidget(button_box)

        next(iter(answer_inputs.values())).setFocus()

        result = dialog.exec()
        dialog.deleteLater()

        return result

     
    def open_paper_details(self, row, column):
        paper = self.papers[row]

        dialog = QDialog(self)
        dialog.setWindowTitle("Paper Details")
        dialog.resize(700, 550)

        layout = QVBoxLayout(dialog)

        title_label = QLabel(paper.get("title", "Untitled"))
        title_label.setWordWrap(True)

        title_label.setStyleSheet("""
            font-size: 20px;
            font-weight: bold;
        """)

        layout.addWidget(title_label)
        author_label = QLabel(
            paper.get("author") or "Unknown Author"
        )
        author_label.setWordWrap(True)

        status = self.library_table.item(row, 3).text()
        status_label = QLabel(status)

        header_layout = QHBoxLayout()
        header_layout.addWidget(author_label, 1)
        header_layout.addWidget(status_label)

        layout.addLayout(header_layout)

        tabs = QTabWidget()

        overview_tab = self.create_overview_tab(paper)
        discovery_tab = self.create_response_tab(
            paper, row, DISCOVERY_QUESTIONS
        )
        journal_tab = self.create_journal_tab(paper, row)
        review_tab = self.create_response_tab(
            paper, row, REVIEW_QUESTIONS, numbered=True
        )
        pdf_text_tab = QWidget()

        tabs.addTab(overview_tab, "Overview")
        tabs.addTab(discovery_tab, "Discovery")
        tabs.addTab(journal_tab, "Reading Journal")
        tabs.addTab(review_tab, "Final Review")
        tabs.addTab(pdf_text_tab, "PDF Text")

        layout.addWidget(tabs)        

        dialog.exec()
        dialog.deleteLater()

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

        result = dialog.exec()
        dialog.deleteLater()

        if result == QDialog.DialogCode.Accepted:
            self.refresh_library()

if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())