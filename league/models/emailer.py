import yagmail
import keyring

class Emailer:
    _sole_instance = None
    sender_address = None

    @classmethod
    def instance(cls):
        if cls._sole_instance is None:
            cls._sole_instance = cls()
        return cls._sole_instance

    @classmethod
    def configure(cls, sender_address):
        cls.sender_address = sender_address

    def __init__(self):
        pass

    def send_plain_email(self, recipients, subject, message):
        service = "email_sender"
        password = keyring.get_password(service, "password")

        with yagmail.SMTP(self.sender_address, password) as yag:
            yag.send(recipients, subject, message)
            for recipient in recipients:
                print(f"Sending mail to: {recipient}")
