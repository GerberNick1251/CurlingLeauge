import datetime
import unittest

from league.competition import Competition
from league.team import Team
from league.team_member import TeamMember
from tests.fake_emailer import FakeEmailer


class CompetitionTests(unittest.TestCase):
    def test_create(self):
        now = datetime.datetime.now()
        t1 = Team(22, "Rangers")
        t2 = Team(26, "Capitals")
        t3 = Team(37, "Penguins")
        c1 = Competition(12, [t1, t2], "New York", None)
        c2 = Competition(25, [t2, t3], "Washington D.C.", now)

        self.assertEqual("New York", c1.location)
        self.assertEqual(12, c1.oid)
        self.assertIsNone(c1.date_time)
        self.assertEqual(2, len(c1.teams_competing))
        self.assertIn(t1, c1.teams_competing)
        self.assertIn(t2, c1.teams_competing)
        self.assertNotIn(t3, c1.teams_competing)

        self.assertEqual("Washington D.C.", c2.location)
        self.assertEqual(25, c2.oid)
        self.assertEqual(now, c2.date_time)
        self.assertEqual(2, len(c2.teams_competing))
        self.assertNotIn(t1, c2.teams_competing)
        self.assertIn(t2, c2.teams_competing)
        self.assertIn(t3, c2.teams_competing)

    def test_sends_mail(self):
        now = datetime.datetime.now()
        t1 = Team(22, "Rangers")
        t2 = Team(26, "Capitals")
        t3 = Team(37, "Penguins")
        c1 = Competition(12, [t1, t2], "New York", None)
        c2 = Competition(25, [t2, t3], "Washington D.C.", now)

        tm1 = TeamMember(5, "Blue", "bird@toronto.com")
        tm2 = TeamMember(6, "Jay", "color@toronto.com")

        tm3 = TeamMember(7, "Red", "birds@toronto.com")
        tm4 = TeamMember(8, "Orange", "colors@toronto.com")

        t1.add_member(tm1)
        t1.add_member(tm2)

        t2.add_member(tm3)
        t2.add_member(tm4)

        fe = FakeEmailer()
        c1.send_email(fe, "Ohtani", "He signed with the Dodgers")
        self.assertIn("bird@toronto.com", fe.recipients)
        self.assertIn("color@toronto.com", fe.recipients)
        self.assertIn("birds@toronto.com", fe.recipients)
        self.assertIn("colors@toronto.com", fe.recipients)
        self.assertEqual(4, len(fe.recipients))
        self.assertEqual("Ohtani", fe.subject)
        self.assertEqual("He signed with the Dodgers", fe.message)

    def test_str(self):
        now = datetime.datetime.now()
        input = now.strftime("%d/%m/%Y %H:%M")
        t1 = Team(22, "Rangers")
        t2 = Team(26, "Capitals")
        t3 = Team(37, "Penguins")
        c1 = Competition(12, [t1, t2], "New York", None)
        c2 = Competition(25, [t2, t3], "Washington D.C.", now)

        tm1 = TeamMember(5, "Blue", "bird@toronto.com")
        tm2 = TeamMember(6, "Jay", "color@toronto.com")

        tm3 = TeamMember(7, "Red", "birds@toronto.com")
        tm4 = TeamMember(8, "Orange", "colors@toronto.com")

        t1.add_member(tm1)
        t1.add_member(tm2)

        t2.add_member(tm3)
        t2.add_member(tm4)

        self.assertEqual("Competition at New York with Rangers vs. Capitals", str(c1))
        self.assertEqual(f"Competition at Washington D.C. on {input} with Capitals vs. Penguins", str(c2))