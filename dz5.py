
import sys
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QLineEdit, QComboBox, QCheckBox, QPushButton,
    QTableWidget, QTableWidgetItem, QStatusBar,
    QHBoxLayout, QVBoxLayout, QLabel
)
from PyQt6.QtCore import Qt


class LibraryApp(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Моя библиотека")
        self.resize(800, 500)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QHBoxLayout()
        central_widget.setLayout(main_layout)

        left_widget = QWidget()
        left_layout = QVBoxLayout()
        left_widget.setLayout(left_layout)

        self.title_edit = QLineEdit()
        left_layout.addWidget(QLabel("Название:"))
        left_layout.addWidget(self.title_edit)

        self.author_edit = QLineEdit()
        left_layout.addWidget(QLabel("Автор:"))
        left_layout.addWidget(self.author_edit)

        self.year_edit = QLineEdit()
        left_layout.addWidget(QLabel("Год:"))
        left_layout.addWidget(self.year_edit)

        self.genre_combo = QComboBox()
        self.genre_combo.addItems(["Роман", "Детектив", "Фантастика"])
        left_layout.addWidget(QLabel("Жанр:"))
        left_layout.addWidget(self.genre_combo)

        self.read_checkbox = QCheckBox("Прочитано")
        left_layout.addWidget(self.read_checkbox)

        self.add_button = QPushButton("Добавить")
        self.clear_button = QPushButton("Очистить")
        self.exit_button = QPushButton("Выход")

        left_layout.addWidget(self.add_button)
        left_layout.addWidget(self.clear_button)
        left_layout.addWidget(self.exit_button)
        left_layout.addStretch()

        right_widget = QWidget()
        right_layout = QVBoxLayout()
        right_widget.setLayout(right_layout)

        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(
            ["Название", "Автор", "Год", "Жанр", "Прочитано"]
        )
        self.table.setSortingEnabled(True)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)

        right_layout.addWidget(self.table)

        main_layout.addWidget(left_widget, 1)
        main_layout.addWidget(right_widget, 2)

        status_bar = QStatusBar()
        self.setStatusBar(status_bar)
        self.statusBar().showMessage("Готово")

        self.add_button.clicked.connect(self.add_book)
        self.clear_button.clicked.connect(self.clear_form)
        self.exit_button.clicked.connect(self.close)

    def add_book(self):
        title = self.title_edit.text().strip()
        author = self.author_edit.text().strip()
        year = self.year_edit.text().strip()
        genre = self.genre_combo.currentText()
        read = "Да" if self.read_checkbox.isChecked() else "Нет"

        if not title or not author:
            self.statusBar().showMessage("Название и автор обязательны")
            return

        row = self.table.rowCount()
        self.table.insertRow(row)

        self.table.setItem(row, 0, QTableWidgetItem(title))
        self.table.setItem(row, 1, QTableWidgetItem(author))
        self.table.setItem(row, 2, QTableWidgetItem(year))
        self.table.setItem(row, 3, QTableWidgetItem(genre))
        self.table.setItem(row, 4, QTableWidgetItem(read))

        self.statusBar().showMessage("Книга добавлена")
        self.clear_form()

    def clear_form(self):
        self.title_edit.clear()
        self.author_edit.clear()
        self.year_edit.clear()
        self.genre_combo.setCurrentIndex(0)
        self.read_checkbox.setChecked(False)
        self.statusBar().showMessage("Форма очищена")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = LibraryApp()
    window.show()
    sys.exit(app.exec())
