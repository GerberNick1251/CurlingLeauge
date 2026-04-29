from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout,
    QHBoxLayout, QPushButton, QListWidget, QLineEdit, QFileDialog, QLabel, QMessageBox
)
from league.models.league_database import LeagueDatabase
from league.models.league import League
from league.ui.league_editor import LeagueEditor  # Edit window for teams


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Curling League Manager")
        self.db = LeagueDatabase.instance()

        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout()
        central_widget.setLayout(layout)

        # League list
        self.list_widget = QListWidget()
        layout.addWidget(self.list_widget)

        # Adding a league
        input_layout = QHBoxLayout()
        self.name_input = QLineEdit()
        input_layout.addWidget(QLabel("League Name:"))
        input_layout.addWidget(self.name_input)
        layout.addLayout(input_layout)

        # Buttons
        btn_layout = QHBoxLayout()
        self.add_btn = QPushButton("Add League")
        self.edit_btn = QPushButton("Edit League")
        self.delete_btn = QPushButton("Delete League")
        self.load_btn = QPushButton("Load Database")
        self.save_btn = QPushButton("Save Database")
        btn_layout.addWidget(self.add_btn)
        btn_layout.addWidget(self.edit_btn)
        btn_layout.addWidget(self.delete_btn)
        btn_layout.addWidget(self.load_btn)
        btn_layout.addWidget(self.save_btn)
        layout.addLayout(btn_layout)

        # Connections
        self.add_btn.clicked.connect(self.add_league)
        self.edit_btn.clicked.connect(self.edit_league)
        self.delete_btn.clicked.connect(self.delete_league)
        self.load_btn.clicked.connect(self.load_database)
        self.save_btn.clicked.connect(self.save_database)
        self.list_widget.itemClicked.connect(self.load_selected_league)

        self.refresh()

    def refresh(self):
        self.list_widget.clear()
        for league in self.db.leagues:
            self.list_widget.addItem(league.name)

    def load_selected_league(self):
        row = self.list_widget.currentRow()
        if row >= 0:
            league = self.db.leagues[row]
            self.name_input.setText(league.name)

    def add_league(self):
        name = self.name_input.text().strip()

        if not name:
            QMessageBox.warning(self, "Input Error", "League name is required.")
            return

        # Check for duplicate league name
        for l in self.db.leagues:
            if l.name.lower() == name.lower():
                QMessageBox.critical(
                    self,
                    "Duplicate League",
                    f"A league named '{name}' already exists."
                )
                return

        oid = self.db.next_oid()
        league = League(oid, name)
        self.db.add_league(league)

        self.name_input.clear()
        self.refresh()

    def edit_league(self):
        row = self.list_widget.currentRow()
        if row >= 0:
            league = self.db.leagues[row]
            editor = LeagueEditor(league, self)
            editor.exec()
            self.refresh()

    def delete_league(self):
        row = self.list_widget.currentRow()
        if row >= 0:
            league = self.db.leagues[row]
            self.db.remove_league(league)
            self.name_input.clear()
            self.refresh()

    def load_database(self):
        file_name, _ = QFileDialog.getOpenFileName(
            self, "Load Database", "", "Pickle Files (*.pkl);;All Files (*)"
        )
        if file_name:
            LeagueDatabase.load(file_name)
            self.db = LeagueDatabase.instance()
            self.refresh()

    def save_database(self):
        file_name, _ = QFileDialog.getSaveFileName(
            self, "Save Database", "", "Pickle Files (*.pkl);;All Files (*)"
        )
        if file_name:
            self.db.save(file_name)


if __name__ == "__main__":
    import sys
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())