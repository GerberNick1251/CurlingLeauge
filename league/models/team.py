from league.models.identified_object import IdentifiedObject
from league.models.duplicate_exceptions import DuplicateOid, DuplicateEmail

class Team(IdentifiedObject):

    def __init__(self, oid, name):
        super().__init__(oid)
        self.name = name
        self._members = []

    @property
    def members(self):
        return self._members

    def add_member(self, member):
        for m in self.members:
            if m.oid == member.oid:
                raise DuplicateOid(member.oid)
            elif m.email.lower() == member.email.lower():
                raise DuplicateEmail(member.email)

        self._members.append(member)

    def member_named(self, s):
        return next((team_member for team_member in self.members if team_member.name == s), None)

    def remove_member(self, member):
        self.members.remove(member)

    def send_email(self, emailer, subject, message):
        emailer.send_plain_email(list(team_members.email for team_members in self.members), subject, message)

    def __str__(self):
        return f"{self.name}: {len(self.members)} members"