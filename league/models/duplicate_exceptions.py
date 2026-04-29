class DuplicateOid(Exception):
    def __init__(self, oid):
        self.oid = oid
        super().__init__(f"Duplicate OID: {oid}")


class DuplicateEmail(Exception):
    def __init__(self, email):
        self.email = email
        super().__init__(f"Duplicate Email: {email}")