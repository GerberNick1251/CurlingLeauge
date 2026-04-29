from league.models.identified_object import IdentifiedObject

class Competition(IdentifiedObject):
    def __init__(self, oid, teams, location, datetime = None):
        super().__init__(oid)
        self._teams_competing = teams
        self.location = location
        self.date_time = datetime

    @property
    def teams_competing(self):
        return self._teams_competing

    def send_email(self, emailer, subject, message):
        members = {team_member for team in self._teams_competing for team_member in team.members}
        emails = [team_member.email for team_member in members]
        emailer.send_plain_email(emails, subject, message)

    def __str__(self):
        datetime_str = f" on {self.date_time.strftime("%d/%m/%Y %H:%M")}" if self.date_time else ""
        return f"Competition at {self.location}{datetime_str} with {self._teams_competing[0].name} vs. {self._teams_competing[1].name}"