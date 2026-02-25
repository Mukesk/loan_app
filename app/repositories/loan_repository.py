
# app/repositories/loan_repository.py

# (Only data operations — NO business logic)

from app.core.db import db


class LoanRepository:

    def create(self, applicant_name, income, loan_amount):
        loan = {
            "id": db.loan_id_counter,
            "applicant_name": applicant_name,
            "income": income,
            "loan_amount": loan_amount,
            "status": "PENDING"
        }

        db.loans.append(loan)
        db.loan_id_counter += 1
        return loan

    def get_by_id(self, loan_id):
        return next((l for l in db.loans if l["id"] == loan_id), None)

    def get_all(self):
        return db.loans

    def update_status(self, loan, status):
        loan["status"] = status
        return loan