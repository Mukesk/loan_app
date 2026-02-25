

# app/core/db.py

class InMemoryDB:
    def __init__(self):
        self.loans = []
        self.loan_id_counter = 1

db = InMemoryDB()