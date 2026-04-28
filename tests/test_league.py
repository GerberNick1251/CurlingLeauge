import unittest

from league.competition import Competition
from league.duplicate_exceptions import DuplicateOid
from league.league import League
from league.team import Team
from league.team_member import TeamMember


class LeagueTests(unittest.TestCase):
    def test_create(self):
        league = League(1, "AL State Curling league")
        self.assertEqual(1, league.oid)
        self.assertEqual("AL State Curling league", league.name)
        self.assertEqual([], league.teams)
        self.assertEqual([], league.competitions)

    def test_adding_team_adds_to_teams(self):
        t = Team(1, "Ice Maniacs")
        league = League(1, "AL State Curling league")
        self.assertNotIn(t, league.teams)
        league.add_team(t)
        self.assertIn(t, league.teams)

        with self.assertRaises(DuplicateOid):
            t2 = Team(1, "Badgers")
            league.add_team(t2)

    def test_removing_teams(self):
        t = Team(1, "Ice Maniacs")
        league = League(1, "AL State Curling league")
        self.assertNotIn(t, league.teams)
        league.add_team(t)
        self.assertIn(t, league.teams)
        league.remove_team(t)
        self.assertNotIn(t, league.teams)

        t2 = Team(2, "Fire")
        t3 = Team(3, "Wind")
        league.add_team(t)
        league.add_team(t2)
        league.add_team(t3)
        c1 = Competition(4, [t, t2], "Canada")
        league.add_competition(c1)

        with self.assertRaises(ValueError):
            league.remove_team(t)

        league.remove_team(t3)
        self.assertNotIn(t3, league.teams)



    def test_adding_competition_adds_to_competitions(self):
        with self.assertRaises(ValueError):
            c = Competition(1, [], "Local tourney", None)
            league_fake = League(3, "Fake League")
            league_fake.add_competition(c)

        p1 = TeamMember(1, "Fred", "fred")
        p2 = TeamMember(2, "Barney", "barney")
        t1 = Team(1, "t1")
        t2 = Team(2, "t2")

        league = League(13, "AL State Curling league")
        league.add_team(t1)
        league.add_team(t2)
        c2 = Competition(2, [t1, t2], "Mexico")
        league.add_competition(c2)

        self.assertIn(c2, league.competitions)

        with self.assertRaises(ValueError):
            t3 = Team(5, "Hawks")
            c3 = Competition(5, [t1, t3], "San Jose")
            league.add_competition(c3)

        with self.assertRaises(DuplicateOid):
            c4 = Competition(2, [t1, t2], "Rome")
            league.add_competition(c4)

    @staticmethod
    def build_league():
        league = League(1, "Some league")
        t1 = Team(1, "t1")
        t2 = Team(2, "t2")
        t3 = Team(3, "t3")
        all_teams = [t1, t2, t3]
        league.add_team(t1)
        league.add_team(t2)
        league.add_team(t3)
        tm1 = TeamMember(1, "Fred", "fred")
        tm2 = TeamMember(2, "Barney", "barney")
        tm3 = TeamMember(3, "Wilma", "wilma")
        tm4 = TeamMember(4, "Betty", "betty")
        tm5 = TeamMember(5, "Pebbles", "pebbles")
        tm6 = TeamMember(6, "Bamm-Bamm", "bam-bam")
        tm7 = TeamMember(7, "Dino", "dino")
        tm8 = TeamMember(8, "Mr. Slate", "mrslate")
        t1.add_member(tm1)
        t1.add_member(tm2)
        t1.add_member(tm6)
        t2.add_member(tm3)
        t2.add_member(tm4)
        t2.add_member(tm5)
        t3.add_member(tm6)
        t3.add_member(tm7)
        t3.add_member(tm8)
        # every team plays every other team twice
        oid = 1
        for c in [Competition(oid := oid + 1, [team1, team2], team1.name + " vs " + team2.name, None)
                  for team1 in all_teams
                  for team2 in all_teams
                  if team1 != team2]:
            league.add_competition(c)
        return league

    def test_team_named(self):
        league = self.build_league()
        t = league.team_named("t1")
        self.assertEqual(league.teams[0], t)
        t = league.team_named("t3")
        self.assertEqual(league.teams[2], t)
        t = league.team_named("bogus")
        self.assertIsNone(t)

    def test_big_league(self):
        league = self.build_league()
        t = league.teams[0]
        cs = league.competitions_for_team(t)
        # matchups are (t1, t2), (t1, t3), (t2, t1), (t3, t1) but we don't know what order they will be returned in
        # so use sets.
        cs_names = {c.location for c in cs}  # set comprehension
        self.assertEqual({"t1 vs t2", "t1 vs t3", "t2 vs t1", "t3 vs t1"}, cs_names)
        teams = set(league.teams_for_member(league.teams[2].members[0]))
        self.assertEqual({league.teams[0], league.teams[2]}, teams)

        # Grab a player from the third team
        cs = league.competitions_for_member(league.teams[2].members[1])
        # matchups are (t3, t1), (t3, t2), (t2, t3), (t1, t3) but we don't know what order they will be returned in
        # so use sets.
        cs_names = {c.location for c in cs}  # set comprehensionq
        self.assertEqual({"t3 vs t1", "t3 vs t2", "t2 vs t3", "t1 vs t3"}, cs_names)

    def test_str(self):
        league = self.build_league()
        self.assertEqual("Some league: 3 teams, 6 competitions", str(league))
