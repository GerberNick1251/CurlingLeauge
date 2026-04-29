import unittest
from league.models import TeamMember
from league.tests.fake_emailer import FakeEmailer

class TeamMemberTests(unittest.TestCase):
    def test_create(self):
        oid = 1
        name = "Bob"
        email = "Bob@gmail.com"
        tm = TeamMember(oid, name, email)
        self.assertEqual(oid, tm.oid)
        self.assertEqual(name, tm.name)
        self.assertEqual(email, tm.email)

        oid = 2
        name = "Joe Bob"
        email = "jo_bob@gmail.com"
        tm2 = TeamMember(oid, name, email)
        self.assertEqual(oid, tm2.oid)
        self.assertEqual(name, tm2.name)
        self.assertEqual(email, tm2.email)

        oid = 3
        name = ""
        email = ""
        tm3 = TeamMember(oid, name, email)
        self.assertEqual(oid, tm3.oid)
        self.assertEqual(name, tm3.name)
        self.assertEqual(email, tm3.email)

    def test_equality_based_on_id(self):
        tm_1 = TeamMember(1, "Joe Smith", "js_name@gmail.com")
        tm_2 = TeamMember(1, "Jane", "jane13@aol.com")
        tm_3 = TeamMember(2, "Louis", "lane@yahoo.com")
        tm_4 = TeamMember(3, "Louis", "lane@yahoo.com")

        # team members must be equal to themselves
        self.assertTrue(tm_1 == tm_1)
        self.assertTrue(tm_2 == tm_2)
        self.assertTrue(tm_3 == tm_3)

        # same id are equal, even if other fields different
        self.assertTrue(tm_1 == tm_2)

        # different ids are not equal, even if other fields the same
        self.assertTrue(tm_3 != tm_4)

    def test_hash_based_on_id(self):
        tm_1 = TeamMember(1, "Alfredo", "pasta@gmail.com")
        tm_2 = TeamMember(1, "Pizza", "pizza@gmail.com")
        tm_3 = TeamMember(2, "Josh", "josh@gmail.com")

        # hash depends only on id
        self.assertTrue(hash(tm_1) == hash(tm_2))

        # objects with different id's may have different hash codes
        # note: this is not a requirement of the hash function but
        # for the case of id == 1 and id == 2 we can verify that their
        # hash codes are different in a REPL (just print(hash(1)) etc).
        self.assertTrue(hash(tm_1) != hash(tm_3))

    def test_str(self):
        tm_1 = TeamMember(1, "Mark Jones", "mjones@aol.com")
        tm_2 = TeamMember(2, "Hannah", "hannah@af.mil.com")
        self.assertEqual("Mark Jones<mjones@aol.com>", str(tm_1))
        self.assertEqual("Hannah<hannah@af.mil.com>", str(tm_2))

    def test_sends_email(self):
        tm_1 = TeamMember(1, "Leia", "rebellion@gmail.com")
        tm_2 = TeamMember(2, "Luke", "force@gmail.com")
        fe = FakeEmailer()
        tm_1.send_email(fe, "Darth Vader", "He is our dad")
        self.assertEqual(["rebellion@gmail.com"], fe.recipients)
        self.assertEqual("Darth Vader", fe.subject)
        self.assertEqual("He is our dad", fe.message)
        tm_2.send_email(fe, "Re: Darth Vader", "No way!")
        self.assertEqual(["force@gmail.com"], fe.recipients)
        self.assertEqual("Re: Darth Vader", fe.subject)
        self.assertEqual("No way!", fe.message)

if __name__ == '__main__':
    unittest.main()