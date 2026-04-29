from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QPushButton, QListWidget,
    QLineEdit, QLabel, QHBoxLayout, QMessageBox
)

from league.models.duplicate_exceptions import DuplicateEmail, DuplicateOid
from league.models.team_member import TeamMember

class TeamEditor(QDialog):
    def __init__(self, team, parent=None):
        super().__init__(parent)
        self.setWindowTitle(f"Editing Team: {team.name}")
        self.team = team
        self.oid = len(team.members)
        self.list_widget = QListWidget()

        # Inline inputs
        self.name_input = QLineEdit()
        self.email_input = QLineEdit()

        input_layout = QHBoxLayout()
        input_layout.addWidget(QLabel("Name:"))
        input_layout.addWidget(self.name_input)
        input_layout.addWidget(QLabel("Email:"))
        input_layout.addWidget(self.email_input)

        # Buttons
        add_btn = QPushButton("Add Member")
        update_btn = QPushButton("Update Member")
        delete_btn = QPushButton("Delete Member")

        layout = QVBoxLayout()
        layout.addWidget(self.list_widget)
        layout.addLayout(input_layout)
        layout.addWidget(add_btn)
        layout.addWidget(update_btn)
        layout.addWidget(delete_btn)

        self.setLayout(layout)

        # Connections
        add_btn.clicked.connect(self.add_member)
        update_btn.clicked.connect(self.update_member)
        delete_btn.clicked.connect(self.delete_member)
        self.list_widget.itemClicked.connect(self.load_selected_member)

        self.refresh()

    def refresh(self):
        self.list_widget.clear()
        for m in self.team.members:
            self.list_widget.addItem(f"{m.name} ({m.email})")

    def add_member(self):
        name = self.name_input.text().strip()
        email = self.email_input.text().strip()

        if not name or not email:
            QMessageBox.warning(self, "Input Error", "Name and email are required.")
            return

        new_member = TeamMember(self.oid, name, email)

        try:
            if hasattr(self.team, "add_member"):
                self.team.add_member(new_member)
            else:
                self.team.members.append(new_member)

            self.oid = len(self.team.members)
            self.clear_inputs()
            self.refresh()
        except DuplicateOid:
            QMessageBox.critical(
                self,
                "Duplicate ID",
                f"A member with ID '{new_member.oid}' already exists."
            )
        except DuplicateEmail:
            QMessageBox.critical(
                self,
                "Duplicate Email",
                f"A member with email '{new_member.email}' already exists."
            )

    def update_member(self):
        row = self.list_widget.currentRow()
        if row >= 0:
            member = self.team.members[row]

            name = self.name_input.text().strip()
            email = self.email_input.text().strip()

            if not name or not email:
                QMessageBox.warning(self, "Input Error", "Name and email are required.")
                return

            for m in self.team.members:
                if m is not member and m.email.lower() == email.lower():
                    QMessageBox.critical(
                        self,
                        "Duplicate Email",
                        f"The email '{email}' is already used by another team member."
                    )
                    return

            member.name = name
            member.email = email
            self.refresh()

    def delete_member(self):
        row = self.list_widget.currentRow()
        if row >= 0:
            member = self.team.members[row]

            if hasattr(self.team, "remove_member"):
                self.team.remove_member(member)
            else:
                del self.team.members[row]

            self.refresh()

    def load_selected_member(self):
        row = self.list_widget.currentRow()
        if row >= 0:
            member = self.team.members[row]
            self.name_input.setText(member.name)
            self.email_input.setText(member.email)

    def clear_inputs(self):
        self.name_input.clear()
        self.email_input.clear()