from league.models.duplicate_exceptions import DuplicateOid
from league.models.identified_object import IdentifiedObject

class League(IdentifiedObject):
    def __init__(self, oid, name):
        super().__init__(oid)
        self.name = name
        self._teams = []
        self._competitions = []

    @property
    def teams(self):
        return self._teams

    @property
    def competitions(self):
        return self._competitions

    def add_team(self, team):
        if team in self._teams:
            raise DuplicateOid(team.oid)

        self._teams.append(team)

    def remove_team(self, team):
        if team in self._teams:
            for competition in self._competitions:
                if team in competition.teams_competing:
                    raise ValueError("Team is in a competition and cannot be removed")

            self._teams.remove(team)

    def team_named(self, team_name):
        return next((team for team in self._teams if team.name == team_name), None)

    def add_competition(self, competition):

        if competition in self._competitions:
            raise DuplicateOid(competition.oid)

        if len(competition.teams_competing) <= 1:
            raise ValueError("There must be at least two teams in the competition")

        for team in competition.teams_competing:
            if team not in self._teams:
                raise ValueError(f"Team {team} is not part of the league")

        self._competitions.append(competition)

    def teams_for_member(self, member):
        return [team for team in self._teams if member in team.members]

    def competitions_for_team(self, team):
        return [competition for competition in self._competitions if team in competition.teams_competing]

    def competitions_for_member(self, member):
        teams_player = self.teams_for_member(member)
        competition_player = {competition for team in teams_player for competition in self.competitions_for_team(team)}
        return list(competition_player)

    def __str__(self):
        return f"{self.name}: {len(self._teams)} teams, {len(self._competitions)} competitions"