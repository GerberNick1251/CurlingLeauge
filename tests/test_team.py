from league.team import Team
from league.team_member import TeamMember
import unittest

from tests.fake_emailer import FakeEmailer
from league.duplicate_exceptions import DuplicateOid, DuplicateEmail


class TeamTests(unittest.TestCase):
    def test_create(self):
        name = "Ryan Jones"
        oid = 10
        t = Team(oid, name)
        self.assertEqual(name, t.name)
        self.assertEqual(oid, t.oid)
        self.assertEqual([], t.members)

        name = ""
        oid = 12
        t = Team(oid, name)
        self.assertEqual(name, t.name)
        self.assertEqual(oid, t.oid)
        self.assertEqual([], t.members)

    def test_adding_adds_to_members(self):
        t = Team(1, "White Sox")
        tm1 = TeamMember(5, "Frank Thomas", "frank@gmail.com")
        tm2 = TeamMember(6, "Paul Konerko", "paul@gmail.com")
        t.add_member(tm1)
        self.assertIn(tm1, t.members)
        self.assertNotIn(tm2, t.members)
        t.add_member(tm2)
        self.assertIn(tm1, t.members)
        self.assertIn(tm2, t.members)

        t2 = Team(3, "Cubs")
        self.assertEqual([], t2.members)
        tm3 = TeamMember(4, "Sammy Sosa", "sammy@gmail.com")
        t2.add_member(tm3)
        self.assertIn(tm3, t2.members)
        tm4 = TeamMember(5, "Peter", "peter@gmail!.com")
        t2.add_member(tm4)
        self.assertIn(tm4, t2.members)

        with self.assertRaises(DuplicateOid):
            tm5 = TeamMember(4, "Joe", "email@email.com")
            t2.add_member(tm5)

        with self.assertRaises(DuplicateEmail):
            tm6 = TeamMember(5, "Joe", "sammy@gmail.com")
            t2.add_member(tm6)

    def test_removing_removes_from_members(self):
        t = Team(1, "Red Sox")
        tm1 = TeamMember(5, "David", "david@aol.com")
        tm2 = TeamMember(6, "Ortiz", "ortiz@yahoo.com")
        t.add_member(tm1)
        t.add_member(tm2)

        self.assertEqual(2, len(t.members))
        t.remove_member(tm1)
        self.assertNotIn(tm1, t.members)
        self.assertIn(tm2, t.members)

        t.remove_member(tm2)
        self.assertNotIn(tm2, t.members)
        self.assertEqual([], t.members)

    def test_member_named(self):
        t = Team(1, "New York Yankees")
        t.add_member(TeamMember(2, "Babe Ruth", "ruth@ny.com"))
        t.add_member(TeamMember(3, "Judge", "judge@ny.com"))
        t.add_member(TeamMember(4, "Derek_Jeter", "jeter@ny.com"))
        self.assertEqual(t.members[0], t.member_named("Babe Ruth"))
        self.assertEqual(t.members[1], t.member_named("Judge"))
        self.assertEqual(t.members[2], t.member_named("Derek_Jeter"))
        self.assertIsNone(t.member_named("David Ortiz"))

        t.add_member(TeamMember(6, "", "null@nowhere.com"))
        self.assertEqual(t.members[3], t.member_named(""))
        

    def test_sends_email(self):
        t = Team(1, "Blue Jays")
        tm1 = TeamMember(5, "Blue", "bird@toronto.com")
        tm2 = TeamMember(6, "Jay", "color@toronto.com")
        t.add_member(tm1)
        t.add_member(tm2)
        fe = FakeEmailer()
        t.send_email(fe, "Ohtani", "He signed with the Dodgers")
        self.assertIn("bird@toronto.com", fe.recipients)
        self.assertIn("color@toronto.com", fe.recipients)
        self.assertEqual(2, len(fe.recipients))
        self.assertEqual("Ohtani", fe.subject)
        self.assertEqual("He signed with the Dodgers", fe.message)

    def test_str(self):
        t = Team(1, "Blue Jays")
        tm1 = TeamMember(5, "Blue", "bird@toronto.com")
        tm2 = TeamMember(6, "Jay", "color@toronto.com")
        t.add_member(tm1)
        t.add_member(tm2)

        self.assertEqual("Blue Jays: 2 members", str(t))

        t.remove_member(tm1)
        t.remove_member(tm2)
        self.assertEqual("Blue Jays: 0 members", str(t))
