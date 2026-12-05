from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class Loan(BaseModel):
    age: int
    income: float
    loan_amount: float
    Employment_year: int


@router.post("/Check_loan")
def check_loan(application: Loan):
    if application.income > 100000 and application.Employment_year > 2:
        decision = "Loan Approved"
    else:
        decision = "Loan Denied"

    return {
        "age": application.age,
        "decision": decision,
    }