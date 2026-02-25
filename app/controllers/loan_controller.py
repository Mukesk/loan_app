
# app/controllers/loan_controller.py

# (HTTP Layer — No Business Logic)

from fastapi import APIRouter, Depends
from typing import List
from app.schemas.loan_schema import LoanCreate, LoanResponse, LoanStatusResponse
from app.services.loan_service import LoanService
from app.dependencies.loan_dependency import get_loan_service

router = APIRouter()


@router.post("/loans", response_model=LoanResponse, status_code=201)
def create_loan(
    loan: LoanCreate,
    service: LoanService = Depends(get_loan_service)
):
    return service.create_loan(
        loan.applicant_name,
        loan.income,
        loan.loan_amount
    )


@router.get("/loans/{loan_id}", response_model=LoanResponse)
def get_loan(
    loan_id: int,
    service: LoanService = Depends(get_loan_service)
):
    return service.get_loan(loan_id)


@router.get("/loans", response_model=List[LoanResponse])
def get_loans(
    service: LoanService = Depends(get_loan_service)
):
    return service.get_all_loans()


@router.put("/loans/{loan_id}/approve", response_model=LoanStatusResponse)
def approve_loan(
    loan_id: int,
    service: LoanService = Depends(get_loan_service)
):
    return service.approve_loan(loan_id)


@router.put("/loans/{loan_id}/reject", response_model=LoanStatusResponse)
def reject_loan(
    loan_id: int,
    service: LoanService = Depends(get_loan_service)
):
    return service.reject_loan(loan_id)