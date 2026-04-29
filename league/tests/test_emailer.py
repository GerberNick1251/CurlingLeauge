import unittest
from unittest.mock import patch, call
from league.models import emailer


class EmailerTests(unittest.TestCase):

    @patch("builtins.print")
    def test_send_plain_mail(self, mock_print):
        recipients = ["gerbertest1251@gmail.com", "gerbernd1251@gmail.com"]
        subject = "Test subject"
        message = "Test message"

        testemailer = emailer.Emailer()
        testemailer.configure("gerbertest1251@gmail.com")
        testemailer.send_plain_email(recipients, subject, message)

        expectedcalls = [call("Sending mail to: gerbertest1251@gmail.com"),
                         call("Sending mail to: gerbernd1251@gmail.com")]

        mock_print.assert_has_calls(expectedcalls, any_order=False)

    def test_singleton(self):
        e1 = emailer.Emailer.instance()
        e2 = emailer.Emailer.instance()
        self.assertIs(e1, e2)

    def test_configure(self):
        emailer.Emailer.configure("test@gmail.com")
        self.assertEqual(emailer.Emailer.sender_address, "test@gmail.com")