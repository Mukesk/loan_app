
# app/services/loan_service.py

# (Business Rules Implemented Here)

from fastapi import HTTPException


class LoanService:

    def __init__(self, repo):
        self.repo = repo

    def create_loan(self, applicant_name, income, loan_amount):

        # Business Rule: income must be valid
        if income <= 0:
            raise HTTPException(400, "Income must be greater than zero")

        # Business Rule: eligibility = income × 10
        max_eligible = income * 10

        if loan_amount > max_eligible:
            raise HTTPException(
                400,
                "Loan amount exceeds eligibility limit"
            )

        return self.repo.create(applicant_name, income, loan_amount)

    def get_loan(self, loan_id):
        loan = self.repo.get_by_id(loan_id)
        if not loan:
            raise HTTPException(404, "Loan application not found")
        return loan

    def get_all_loans(self):
        return self.repo.get_all()

    def approve_loan(self, loan_id):
        loan = self.get_loan(loan_id)

        if loan["status"] != "PENDING":
            raise HTTPException(400, "Only pending loans can be approved")

        self.repo.update_status(loan, "APPROVED")

        return {
            "message": "Loan approved successfully",
            "status": "APPROVED"
        }

    def reject_loan(self, loan_id):
        loan = self.get_loan(loan_id)

        if loan["status"] != "PENDING":
            raise HTTPException(400, "Only pending loans can be rejected")

        self.repo.update_status(loan, "REJECTED")

        return {
            "message": "Loan rejected",
            "status": "REJECTED"
        }