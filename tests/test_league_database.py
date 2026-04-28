import unittest

from league.league import League
from league.league_database import LeagueDatabase
from tests import test_league

class LeagueTest(unittest.TestCase):

    def setUp(self):
        LeagueDatabase._sole_instance = None

    def test_instance(self):
        e1 = LeagueDatabase.instance()
        e2 = LeagueDatabase.instance()
        self.assertIs(e1, e2)

    def test_init(self):
        e1 = LeagueDatabase.instance()
        self.assertEqual([], e1.leagues)
        self.assertEqual(0, e1._last_oid)

    def test_add_league(self):
        league1 = test_league.LeagueTests.build_league()
        e1 = LeagueDatabase.instance()
        e1.add_league(league1)
        self.assertEqual(1, len(e1.leagues))

    def test_remove_league(self):
        league1 = test_league.LeagueTests.build_league()
        e1 = LeagueDatabase.instance()
        e1.add_league(league1)
        e1.remove_league(league1)
        self.assertEqual(0, len(e1.leagues))

    def test_league_name(self):
        league1 = test_league.LeagueTests.build_league()
        e1 = LeagueDatabase.instance()
        e1.add_league(league1)
        self.assertEqual(league1, e1.league_named("Some league"))

    def test_next_oid(self):
        e1 = LeagueDatabase.instance()
        league1 = League(e1.next_oid(), "Test")
        self.assertEqual(e1._last_oid, 1)

    def test_save_and_load(self):
        e1 = LeagueDatabase.instance()
        league1 = test_league.LeagueTests.build_league()
        e1.add_league(league1)
        e1.save("leaguedb")

        e1 = LeagueDatabase.instance()
        e1.load("leaguedb")
        self.assertEqual(league1, e1.league_named("Some league"))

    def test_export_and_import_league_team(self):
        e1 = LeagueDatabase.instance()
        league1 = test_league.LeagueTests.build_league()
        e1.add_league(league1)
        e1.export_league_teams(league1, "league1.csv")

        e1 = LeagueDatabase.instance()
        e1.import_league_teams("Some league", "league1.csv")
        self.assertEqual(league1, e1.league_named("Some league"))

