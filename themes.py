from pathlib import Path
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication


LIGHT_THEME = {
    "workspace": "#F2F4F5",
    "panel": "#FFFFFF",
    "sidebar": "#031D30",
    "text": "#031D30",
    "secondary_text": "#475E70",
    "primary": "#006AC2",
    "primary_text": "#FFFFFF",
    "primary_hover": "#005FA8",
    "primary_pressed": "#004C87",
    "accent": "#007E83",
    "border": "#BEC4C9",
    "control_border": "#687C89",
    "focus": "#006AC2",
    "selection": "#D9F5FA",
    "selection_text": "#031D30",
    "disabled_background": "#DFE6EB",
    "disabled_text": "#465A68",
    "danger": "#B42318",
    "table_header": "#031D30",
    "table_header_text": "#F2F4F5",
    "alternate_row": "#F2F6F9",
    "search_match": "#C9F1EF",
    "search_match_text": "#05090D",
    "search_active": "#007E83",
    "search_active_text": "#FFFFFF",
}


DARK_THEME = {
    "workspace": "#05090D",
    "panel": "#101A22",
    "sidebar": "#031D30",
    "text": "#F2F4F5",
    "secondary_text": "#BEC4C9",
    "primary": "#00D9EF",
    "primary_text": "#031D30",
    "primary_hover": "#45E7F7",
    "primary_pressed": "#00B8CC",
    "accent": "#00D9EF",
    "border": "#354854",
    "control_border": "#80929E",
    "focus": "#00D9EF",
    "selection": "#075564",
    "selection_text": "#F2F4F5",
    "disabled_background": "#253440",
    "disabled_text": "#BEC4C9",
    "danger": "#FF7167",
    "table_header": "#031D30",
    "table_header_text": "#F2F4F5",
    "alternate_row": "#14232E",
    "search_match": "#175563",
    "search_match_text": "#F2F4F5",
    "search_active": "#00D9EF",
    "search_active_text": "#031D30",
}

def get_theme(preference="system"):
    if preference == "light":
        return LIGHT_THEME

    if preference == "dark":
        return DARK_THEME

    color_scheme = QApplication.styleHints().colorScheme()

    if color_scheme == Qt.ColorScheme.Dark:
        return DARK_THEME

    return LIGHT_THEME

def get_scroll_focus_stylesheet(theme):
    return f"""
        QScrollArea#previewScroll:focus {{
            border: 1px solid {theme["focus"]};
        }}
    """
def get_library_stylesheet(theme):
    return f"""
        QFrame#libraryWorkspace {{
            background-color: {theme["workspace"]};
        }}

        QLabel#libraryHeading {{
            background-color: transparent;
            color: {theme["text"]};
            font-size: 24px;
            font-weight: bold;
        }}

        QLabel#searchResultCount {{
            background-color: transparent;
            color: {theme["secondary_text"]};
            font-size: 13px;
            font-weight: 500;
        }}
        QFrame#libraryPreview {{
            background-color: {theme["panel"]};
            border: 1px solid {theme["border"]};
            border-radius: 6px;
        }}

        QLabel#previewHeading {{
            background-color: transparent;
            color: {theme["text"]};
            font-family: "Segoe UI";
            font-size: 18px;
            font-weight: 600;
            padding-bottom: 8px;
            border-bottom: 2px solid {theme["accent"]};
        }}

        QLabel#previewTitle {{
            background-color: transparent;
            color: {theme["text"]};
            font-family: "Segoe UI";
            font-size: 17px;
            font-weight: 600;
        }}

        QLabel#previewMetadata {{
            background-color: transparent;
            color: {theme["secondary_text"]};
            font-size: 13px;
        }}

        QTextEdit#previewContent {{
            background-color: {theme["panel"]};
            color: {theme["text"]};
            border: none;
            padding: 2px;
            font-family: "Segoe UI";
            font-size: 14px;
        }}

        QTextEdit#previewContent:focus {{
            border: 1px solid {theme["focus"]};
        }}

        QSplitter#librarySplitter::handle {{
            background-color: {theme["border"]};
        }}

        QSplitter#librarySplitter::handle:hover {{
            background-color: {theme["accent"]};
        }}
        {get_form_controls_stylesheet(theme)}

        {get_button_stylesheet(theme)}

        {get_scroll_focus_stylesheet(theme)}

        {get_table_stylesheet(theme)}
    """


def get_table_stylesheet(theme):
    return f"""

        QTableWidget {{
            background-color: {theme["panel"]};
            alternate-background-color: {theme["alternate_row"]};
            color: {theme["text"]};
            border: 1px solid {theme["border"]};
            gridline-color: {theme["border"]};
            font-size: 14px;
        }}

        QHeaderView::section {{
            background-color: {theme["table_header"]};
            color: {theme["table_header_text"]};
            padding: 10px;
            border: none;
            font-weight: bold;
        }}

        QTableWidget::item:selected {{
            background-color: {theme["selection"]};
            color: {theme["selection_text"]};
        }}

        QTableWidget:focus {{
            border: 1px solid {theme["focus"]};
        }}

        QTableCornerButton::section {{
            background-color: {theme["table_header"]};
            border: none;
        }}
    """

def get_dashboard_stylesheet(theme):
    return f"""
        QScrollArea {{
            background-color: {theme["workspace"]};
            border: none;
        }}

        QWidget#dashboardContent {{
            background-color: {theme["workspace"]};
        }}

        QLabel {{
            background-color: transparent;
            color: {theme["text"]};
            font-family: "Segoe UI";
            font-size: 14px;
        }}

        QLabel#dashboardHeading {{
            font-family: "Orbitron";
            font-size: 22px;
            font-weight: 600;
        }}

        QLabel#dashboardSection {{
            font-size: 19px;
            font-weight: 600;
            padding-bottom: 6px;
            border-bottom: 2px solid {theme["accent"]};
        }}

        QLabel#dashboardEmpty {{
            color: {theme["secondary_text"]};
            font-size: 14px;
            padding: 12px;
        }}

        QLabel#readingDetails {{
            background-color: {theme["panel"]};
            color: {theme["text"]};
            border: 1px solid {theme["border"]};
            border-left: 4px solid {theme["accent"]};
            border-radius: 6px;
            padding: 16px;
            font-size: 15px;
        }}

        QLabel#recentPaper {{
            background-color: {theme["panel"]};
            color: {theme["text"]};
            border: 1px solid {theme["border"]};
            border-radius: 6px;
            padding: 12px;
            font-size: 14px;
        }}

        {get_button_stylesheet(theme)}

        QPushButton#dashboardStat {{
            background-color: {theme["panel"]};
            color: {theme["text"]};
            border: 1px solid {theme["control_border"]};
            border-radius: 6px;
            font-family: "Segoe UI";
            font-size: 16px;
            font-weight: 600;
            padding: 8px;
        }}

        QPushButton#dashboardStat:hover {{
            background-color: {theme["selection"]};
            color: {theme["selection_text"]};
            border: 1px solid {theme["accent"]};
        }}

        QPushButton#dashboardStat:pressed {{
            background-color: {theme["primary"]};
            color: {theme["primary_text"]};
        }}

        QPushButton#dashboardStat:focus {{
            border: 2px solid {theme["focus"]};
        }}
    """

def get_button_stylesheet(theme):
    return f"""
        QPushButton {{
            background-color: {theme["primary"]};
            color: {theme["primary_text"]};
            border: 2px solid {theme["primary"]};
            border-radius: 5px;
            padding: 5px 15px;
            font-weight: bold;
        }}

        QPushButton:hover {{
            background-color: {theme["primary_hover"]};
        }}

        QPushButton:pressed {{
            background-color: {theme["primary_pressed"]};
        }}

        QPushButton:focus {{
            border: 2px solid {theme["text"]};
        }}

        QPushButton:disabled {{
            background-color: {theme["disabled_background"]};
            color: {theme["disabled_text"]};
            border-color: {theme["control_border"]};
        }}
    """

def get_form_controls_stylesheet(theme):
    icons = (Path(__file__).parent / "assets" / "icons").as_posix()
    return f"""
        QLineEdit, QComboBox, QSpinBox,
        QTextEdit, QPlainTextEdit {{
            background-color: {theme["panel"]};
            color: {theme["text"]};
            border: 1px solid {theme["control_border"]};
            border-radius: 5px;
            padding: 5px 10px;
            font-size: 14px;
            selection-background-color: {theme["selection"]};
            selection-color: {theme["selection_text"]};
        }}

        QLineEdit, QTextEdit, QPlainTextEdit {{
            placeholder-text-color: {theme["secondary_text"]};
        }}

        QLineEdit:hover, QComboBox:hover, QSpinBox:hover,
        QTextEdit:hover, QPlainTextEdit:hover {{
            border: 1px solid {theme["focus"]};
        }}

        QLineEdit:focus, QComboBox:focus, QSpinBox:focus,
        QTextEdit:focus, QPlainTextEdit:focus {{
            border: 2px solid {theme["focus"]};
            padding: 4px 9px;
        }}

        QSpinBox {{
            min-height: 30px;
            padding-right: 36px;
        }}

        QSpinBox:focus {{
            padding-right: 35px;
        }}

        QSpinBox::up-button, QSpinBox::down-button {{
            subcontrol-origin: border;
            background-color: #006AC2;
            width: 32px;
        }}

        QSpinBox::up-button {{
            subcontrol-position: top right;
        }}

        QSpinBox::down-button {{
            subcontrol-position: bottom right;
        }}

        QSpinBox::up-button:hover,
        QSpinBox::down-button:hover {{
            background-color: #005FA8;
        }}

        QSpinBox::up-button:pressed,
        QSpinBox::down-button:pressed {{
            background-color: #004C87;
        }}

        QSpinBox::up-arrow {{
            image: url('{icons}/up.svg');
            width: 16px;
            height: 12px;
        }}

        QSpinBox::down-arrow {{
            image: url('{icons}/down.svg');
            width: 16px;
            height: 12px;
        }}

        QSpinBox QLineEdit {{
            background-color: transparent;
            border: none;
            padding: 0px;
        }}

        QComboBox QAbstractItemView {{
            background-color: {theme["panel"]};
            color: {theme["text"]};
            border: 1px solid {theme["control_border"]};
            selection-background-color: {theme["selection"]};
            selection-color: {theme["selection_text"]};
        }}
    """


def get_form_stylesheet(theme):
    return f"""
        QDialog {{
            background-color: {theme["workspace"]};
        }}

        QLabel {{
            background-color: transparent;
            color: {theme["text"]};
            font-size: 14px;
            font-weight: 500;
        }}

        {get_form_controls_stylesheet(theme)}

        {get_button_stylesheet(theme)}
    """

def get_research_stylesheet(theme):
    return f"""
        {get_form_stylesheet(theme)}

        QTabBar, QTabBar::tab, QPushButton {{
            outline: none;
        }}

        QTabWidget::pane {{
            background-color: {theme["panel"]};
            border: 1px solid {theme["border"]};
            border-radius: 5px;
        }}

        QTabBar::tab {{
            background-color: {theme["workspace"]};
            color: {theme["secondary_text"]};
            border: 1px solid {theme["border"]};
            padding: 10px 14px;
            font-size: 14px;
            font-weight: 500;
        }}

        QTabBar::tab:selected {{
            background-color: {theme["panel"]};
            color: {theme["text"]};
            border-bottom: 3px solid {theme["accent"]};
            font-weight: bold;
        }}

        QTabBar::tab:hover:!selected {{
            background-color: {theme["selection"]};
            color: {theme["selection_text"]};
        }}

        QTabBar::tab:focus {{
            border-top: 2px solid {theme["focus"]};
        }}

        QStackedWidget {{
            background-color: {theme["panel"]};
            color: {theme["text"]};
        }}

        QScrollArea {{
            background-color: {theme["panel"]};
            border: none;
        }}

        QScrollArea > QWidget > QWidget {{
            background-color: {theme["panel"]};
            color: {theme["text"]};
        }}

        QPlainTextEdit#personalNotes {{
            background-color: {theme["panel"]};
            color: {theme["text"]};
            font-size: 15px;
            padding: 12px;
            border: 1px solid {theme["control_border"]};
            border-radius: 6px;
        }}

        QPlainTextEdit#personalNotes:focus {{
            border: 2px solid {theme["focus"]};
            padding: 11px;
        }}

        QSplitter::handle {{
            background-color: {theme["border"]};
        }}

        QSplitter::handle:hover {{
            background-color: {theme["accent"]};
        }}

        QLabel#pdfCounter {{
            background-color: transparent;
            color: {theme["text"]};
            font-size: 14px;
            font-weight: bold;
        }}

        QLabel#matchCounter {{
            background-color: transparent;
            color: {theme["accent"]};
            font-size: 14px;
            font-weight: bold;
        }}

        QPushButton#zoomButton {{
            padding: 0px;
            font-size: 22px;
            font-weight: 600;
            border-radius: 5px;
        }}

        QPushButton#deletePaperButton {{
            background-color: {theme["panel"]};
            color: {theme["danger"]};
            border: 1px solid {theme["danger"]};
            border-radius: 5px;
            padding: 6px 12px;
            font-weight: bold;
        }}

        QPushButton#deletePaperButton:hover {{
            background-color: {theme["danger"]};
            color: {theme["panel"]};
        }}

        QPushButton#deletePaperButton:focus {{
            border: 2px solid {theme["danger"]};
        }}
    """

def get_tool_dialog_stylesheet(theme):
    return f"""
        {get_form_stylesheet(theme)}

        {get_scroll_focus_stylesheet(theme)}

        {get_table_stylesheet(theme)}

        QLabel#toolHeading {{
            font-size: 22px;
            font-weight: bold;
            color: {theme["text"]};
        }}

        QListWidget {{
            background-color: {theme["panel"]};
            color: {theme["text"]};
            border: 1px solid {theme["control_border"]};
            border-radius: 6px;
            font-size: 14px;
            padding: 6px;
        }}

        QListWidget::item {{
            padding: 8px;
        }}

        QListWidget::item:selected {{
            background-color: {theme["selection"]};
            color: {theme["selection_text"]};
        }}

        QListWidget::indicator {{
            width: 18px;
            height: 18px;
            border: 2px solid {theme["control_border"]};
            border-radius: 4px;
            background-color: {theme["panel"]};
        }}

        QListWidget::indicator:hover {{
            border-color: {theme["focus"]};
        }}

        QListWidget::indicator:checked {{
            background-color: {theme["primary"]};
            border-color: {theme["text"]};
        }}

        QPushButton#restoreButton {{
            background-color: {theme["danger"]};
            color: {theme["panel"]};
            border: 2px solid {theme["danger"]};
        }}

        QPushButton#restoreButton:hover {{
            background-color: {theme["panel"]};
            color: {theme["danger"]};
        }}

        QPushButton#restoreButton:disabled {{
            background-color: {theme["disabled_background"]};
            color: {theme["disabled_text"]};
            border-color: {theme["control_border"]};
        }}
    """

def get_message_box_stylesheet(theme):
    return f"""
        QMessageBox {{
            background-color: {theme["workspace"]};
        }}

        QMessageBox QLabel {{
            background-color: transparent;
            color: {theme["text"]};
            font-size: 14px;
        }}

        QMessageBox QPushButton {{
            background-color: {theme["primary"]};
            color: {theme["primary_text"]};
            border: 2px solid {theme["primary"]};
            border-radius: 5px;
            padding: 6px 16px;
            min-width: 75px;
            font-weight: bold;
        }}

        QMessageBox QPushButton:hover {{
            background-color: {theme["primary_hover"]};
        }}

        QMessageBox QPushButton:pressed {{
            background-color: {theme["primary_pressed"]};
        }}

        QMessageBox QPushButton:focus {{
            border: 2px solid {theme["text"]};
        }}
    """

def get_sidebar_stylesheet(theme):
    return f"""
        QFrame#sidebar {{
            background-color: {theme["sidebar"]};
            font-family: "Segoe UI";
        }}

        QLabel#brandLabel {{
            background-color: transparent;
        }}

        QLabel#appearanceLabel {{
            background-color: transparent;
            color: #BEC4C9;
            font-size: 13px;
            font-weight: bold;
        }}

        QLabel#sidebarSection {{
            background-color: transparent;
            color: #BEC4C9;
            font-size: 11px;
            font-weight: 600;
            padding-top: 6px;
        }}

        QFrame#sidebar > QPushButton {{
            background-color: transparent;
            color: #F2F4F5;
            border: 2px solid transparent;
            border-radius: 6px;
            padding-left: 12px;
            text-align: left;
            font-family: "Segoe UI";
            font-size: 15px;
        }}

        QFrame#sidebar > QPushButton:hover {{
            background-color: #064469;
        }}

        QFrame#sidebar > QPushButton:pressed {{
            background-color: #005FA8;
        }}

        QFrame#sidebar > QPushButton:checked {{
            background-color: #064469;
            border-left: 3px solid #00D9EF;
            color: #FFFFFF;
            font-weight: bold;
        }}

        QFrame#sidebar > QPushButton:focus {{
            border: 2px solid #00D9EF;
        }}

        QFrame#sidebar > QPushButton#addPaperButton {{
            background-color: #00D9EF;
            color: #031D30;
            padding-left: 0px;
            text-align: center;
            font-weight: bold;
        }}

        QFrame#sidebar > QPushButton#addPaperButton:hover {{
            background-color: #45E7F7;
        }}

        QFrame#sidebar > QPushButton#addPaperButton:pressed {{
            background-color: #00B8CC;
        }}

        QFrame#sidebar > QPushButton#addPaperButton:focus {{
            border: 2px solid #FFFFFF;
        }}

        QFrame#sidebar[compact="true"] > QPushButton {{
            padding: 0px;
            text-align: center;
        }}

        QPushButton#sidebarToggle {{
            color: #BEC4C9;
            font-size: 13px;
        }}

        QMenu {{
            background-color: {theme["panel"]};
            color: {theme["text"]};
            border: 1px solid {theme["control_border"]};
            padding: 5px;
        }}

        QMenu::item {{
            padding: 8px 24px;
        }}

        QMenu::item:selected {{
            background-color: {theme["selection"]};
            color: {theme["selection_text"]};
        }}
    """


def get_sidebar_wordmark(compact=False):
    if compact:
        return (
            '<span style="font-family: Orbitron; '
            'font-size: 24px; font-weight: 600; '
            'color: #00D9EF;">N</span>'
        )

    return (
        '<span style="font-family: Orbitron; '
        'font-size: 22px; font-weight: 600; '
        'color: #00D9EF;">NOETIC</span> '
        '<span style="font-family: Source Serif 4; '
        'font-size: 20px; font-style: italic; '
        'color: #F2F4F5;">Margins</span>'
    )

def scaled_size(base_size, percentage):
    return round(base_size * percentage / 100)


def get_interface_typography(percentage):
    control_size = scaled_size(14, percentage)
    heading_size = scaled_size(22, percentage)
    section_size = scaled_size(18, percentage)
    metadata_size = scaled_size(13, percentage)
    stat_size = scaled_size(16, percentage)

    return f"""
        QLabel,
        QPushButton,
        QLineEdit,
        QComboBox,
        QSpinBox,
        QTableWidget,
        QHeaderView::section,
        QListWidget,
        QComboBox QAbstractItemView {{
            font-size: {control_size}px;
        }}

        QLabel#dashboardHeading,
        QLabel#libraryHeading,
        QLabel#toolHeading {{
            font-size: {heading_size}px;
        }}

        QLabel#dashboardSection,
        QLabel#previewHeading {{
            font-size: {section_size}px;
        }}

        QLabel#searchResultCount,
        QLabel#previewMetadata {{
            font-size: {metadata_size}px;
        }}

        QLabel#readingDetails,
        QLabel#recentPaper,
        QLabel#dashboardEmpty {{
            font-size: {control_size}px;
        }}

        QLabel#previewTitle {{
            font-size: {section_size}px;
        }}

        QPushButton#dashboardStat {{
            font-size: {stat_size}px;
        }}

        QTextEdit#previewContent {{
            font-size: {control_size}px;
        }}
    """


def get_notebook_typography(percentage):
    prose_size = scaled_size(17, percentage)
    question_size = scaled_size(16, percentage)

    return f"""
        QPlainTextEdit#personalNotes,
        QTextEdit#researchResponse,
        QLabel#researchProse {{
            font-family: "Source Serif 4";
            font-size: {prose_size}px;
        }}

        QLabel#researchQuestion {{
            font-family: "Segoe UI";
            font-size: {question_size}px;
            font-weight: 600;
        }}
    """