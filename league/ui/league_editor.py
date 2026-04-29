from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QListWidget, QLineEdit,
    QLabel, QPushButton, QMessageBox, QFileDialog
)
from league.models.team import Team
from league.models.team_member import TeamMember
from league.models.league_database import LeagueDatabase
from league.ui.team_editor import TeamEditor
import csv


class LeagueEditor(QDialog):
    def __init__(self, league, parent=None):
        super().__init__(parent)
        self.league = league
        self.setWindowTitle(f"Editing League: {league.name}")
        self.db = LeagueDatabase.instance()

        layout = QVBoxLayout()
        self.setLayout(layout)

        # Team list
        self.list_widget = QListWidget()
        layout.addWidget(self.list_widget)

        # Adding a team
        input_layout = QHBoxLayout()
        self.name_input = QLineEdit()
        input_layout.addWidget(QLabel("Team Name:"))
        input_layout.addWidget(self.name_input)
        layout.addLayout(input_layout)

        # Buttons
        btn_layout = QHBoxLayout()
        self.add_btn = QPushButton("Add Team")
        self.edit_btn = QPushButton("Edit Team")
        self.delete_btn = QPushButton("Delete Team")
        self.import_btn = QPushButton("Import Teams")
        self.export_btn = QPushButton("Export Teams")
        btn_layout.addWidget(self.add_btn)
        btn_layout.addWidget(self.edit_btn)
        btn_layout.addWidget(self.delete_btn)
        btn_layout.addWidget(self.import_btn)
        btn_layout.addWidget(self.export_btn)
        layout.addLayout(btn_layout)

        # Connections
        self.add_btn.clicked.connect(self.add_team)
        self.edit_btn.clicked.connect(self.edit_team)
        self.delete_btn.clicked.connect(self.delete_team)
        self.import_btn.clicked.connect(self.import_teams)
        self.export_btn.clicked.connect(self.export_teams)
        self.list_widget.itemClicked.connect(self.load_selected_team)

        self.refresh()

    def refresh(self):
        self.list_widget.clear()
        for team in self.league.teams:
            self.list_widget.addItem(team.name)

    def load_selected_team(self):
        row = self.list_widget.currentRow()
        if row < 0 or row >= len(self.league.teams):
            self.name_input.clear()
            return
        team = self.league.teams[row]
        self.name_input.setText(team.name)

    def add_team(self):
        name = self.name_input.text().strip()
        if not name:
            QMessageBox.warning(self, "Input Error", "Team name is required.")
            return

        for t in self.league.teams:
            if t.name.lower() == name.lower():
                QMessageBox.critical(self, "Duplicate Team", f"A team named '{name}' already exists.")
                return

        oid = self.db.next_oid()
        team = Team(oid, name)

        try:
            self.league.add_team(team)
            self.name_input.clear()
            self.refresh()
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def edit_team(self):
        row = self.list_widget.currentRow()
        if row < 0 or row >= len(self.league.teams):
            QMessageBox.warning(self, "No Team Selected", "There are no teams to edit.")
            return

        team = self.league.teams[row]
        editor = TeamEditor(team, self)
        editor.exec()
        self.refresh()

    def delete_team(self):
        row = self.list_widget.currentRow()
        if row < 0 or row >= len(self.league.teams):
            QMessageBox.warning(self, "No Team Selected", "There are no teams to delete.")
            return

        team = self.league.teams[row]
        try:
            self.league.remove_team(team)
            self.name_input.clear()
            self.refresh()
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def import_teams(self):
        file_name, _ = QFileDialog.getOpenFileName(
            self, "Import Teams", "", "CSV Files (*.csv);;All Files (*)"
        )
        if not file_name:
            return

        skipped = 0
        try:
            with open(file_name, "r", encoding="utf-8", newline="") as f:
                reader = csv.reader(f)
                next(reader, None)  # skip header
                for row in reader:
                    if len(row) < 3:
                        continue
                    team_name, member_name, email = row
                    team = next((t for t in self.league.teams if t.name.lower() == team_name.lower()), None)
                    if team is None:
                        team = Team(self.db.next_oid(), team_name)
                        self.league.add_team(team)

                    if any(m.email.lower() == email.lower() for m in team.members):
                        skipped += 1
                        continue

                    team.add_member(TeamMember(self.db.next_oid(), member_name, email))

            self.refresh()
            if skipped:
                QMessageBox.information(self, "Import Complete", f"Skipped {skipped} duplicate members.")
        except Exception as e:
            QMessageBox.critical(self, "Import Error", str(e))

    def export_teams(self):
        if not self.league.teams:
            QMessageBox.warning(self, "No Teams", "There are no teams to export.")
            return

        file_name, _ = QFileDialog.getSaveFileName(
            self, "Export Teams", "", "CSV Files (*.csv);;All Files (*)"
        )
        if not file_name:
            return

        try:
            with open(file_name, "w", encoding="utf-8", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(["Team name", "Member name", "Member email"])
                for team in self.league.teams:
                    for member in team.members:
                        writer.writerow([team.name, member.name, member.email])

            QMessageBox.information(self, "Export Complete", f"Teams exported to {file_name}.")
        except Exception as e:
            QMessageBox.critical(self, "Export Error", str(e))