# app/dependencies/loan_dependency.py

# (Proper Dependency Injection)

from fastapi import Depends
from app.repositories.loan_repository import LoanRepository
from app.services.loan_service import LoanService


def get_loan_repository():
    return LoanRepository()


def get_loan_service(
    repo: LoanRepository = Depends(get_loan_repository)
):
    return LoanService(repo)