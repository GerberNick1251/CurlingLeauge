# Curling League Manager

A PyQt6-based application to manage curling leagues, teams, and team members.  
This project is structured as a Python package (`league`) containing all code.  
Yes I know I made a typo on the repository name.

---

## Project Overview

This project was created as the final assignment for a CPSC-4970-AO5. The application allows you to:

- Manage multiple curling leagues.
- Add, edit, and delete teams and team members.
- Load and save a persistent database using pickle files.
- Import and export league teams using CSV files.

The project implements a **multi-module package** with the following modules:

- ui/  PyQt6 UI modules
- models/  models (League, Team, TeamMember, etc.)
- test/  Unit tests for models

---

## Features

### Main Window

- Shows a list of leagues in the current database.
- Add a league.
- Edit a league (opens the LeagueEditor window).
- Delete a league.
- Load and save the database using file dialogs.

### League Editor

- Shows a list of teams in a selected league.
- Add a team.
- Edit a team (opens TeamEditor window for editing members).
- Delete a team.
- Import/export teams via CSV files.

### Team Editor

- Shows a list of team members.
- Add, update, or delete team members.

---

## Requirements

- Python 3.10+
- PyQt6

Install dependencies via `requirements.txt`:
pip install -r requirements.txt

How to Run:
git clone <your-repo-url>

Go to the location of CurlingLeauge on your device in a terminal

pip install -r requirements.txt
python -m league.main
