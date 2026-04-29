import os
import pickle
import csv

from league.models.team import Team
from league.models.team_member import TeamMember


class LeagueDatabase:
    _sole_instance = None

    @classmethod
    def instance(cls):
        if cls._sole_instance is None:
            cls._sole_instance = LeagueDatabase()
        return cls._sole_instance

    @classmethod
    def load(cls, file_name):
        backup_file = file_name + ".backup"

        try:
            with open(file_name, "rb") as f:
                cls._sole_instance = pickle.load(f)

        except Exception as e:
            print(f"Error loading {file_name}: {e}")

            try:
                with open(backup_file, "rb") as f:
                    cls._sole_instance = pickle.load(f)
                    print(f"Loaded backup file: {backup_file}")

            except Exception as e2:
                print(f"Error loading backup {backup_file}: {e2}")
                cls._sole_instance = LeagueDatabase()

    def __init__(self):
        self._leagues = []
        self._last_oid = 0

    @property
    def leagues(self):
        return self._leagues

    def add_league(self, league):
        if league not in self._leagues:
            self._leagues.append(league)

    def remove_league(self, league):
        if league in self._leagues:
            self._leagues.remove(league)

    def league_named(self, name):
        for league in self._leagues:
            if league.name == name:
                return league
        return None

    def next_oid(self):
        self._last_oid += 1
        return self._last_oid

    def save(self, file_name):
        backup_file = file_name + ".backup"

        try:
            if os.path.exists(file_name):
                os.replace(file_name, backup_file)

            with open(file_name, "wb") as f:
                pickle.dump(self, f)

        except Exception as e:
            print(f"Error saving database: {e}")

    def import_league_teams(self, league, file_name):
        try:
            with open(file_name, "r", encoding="utf-8", newline="") as f:
                reader = csv.reader(f)
                next(reader, None)  # skip header
                for row in reader:
                    if len(row) < 3:
                        continue
                    team_name, member_name, email = row
                    team = league.team_named(team_name)
                    if team is None:
                        team = Team(self.next_oid(), team_name)
                        league.add_team(team)
                    team.add_member(TeamMember(self.next_oid(), member_name, email))
        except Exception as e:
            print(f"Error importing league teams: {e}")

    def export_league_teams(self, league, file_name):
        try:
            with open(file_name, "w", encoding="utf-8", newline="") as f:
                writer = csv.writer(f)

                writer.writerow(["Team name", "Member name", "Member email"])

                for team in league.teams:
                    for member in team.members:
                        writer.writerow([
                            team.name,
                            member.name,
                            member.email
                        ])

        except Exception as e:
            print(f"Error exporting league teams: {e}")