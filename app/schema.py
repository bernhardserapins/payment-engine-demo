import strawberry
from typing import List
from sqlalchemy.orm import Session
from .db import SessionLocal
from .models import Account
from .services import create_account, delete_account, process_payment

@strawberry.type
class AccountType:
    id: int
    name: str
    balance: float


@strawberry.type
class Query:
    @strawberry.field
    def accounts(self) -> List[AccountType]:
        db: Session = SessionLocal()
        return db.query(Account).all()


@strawberry.type
class Mutation:
    @strawberry.mutation
    def create_account(self, name: str, initial_balance: float) -> AccountType:
        db: Session = SessionLocal()
        return create_account(db, name, initial_balance)

    @strawberry.mutation
    def delete_account(self, account_id: int) -> str:
        db: Session = SessionLocal()
        delete_account(db, account_id)
        return "Account deleted"    

    @strawberry.mutation
    def make_payment(self, account_id: int, amount: float) -> str:
        db: Session = SessionLocal()
        process_payment(db, account_id, amount)
        return "Payment successful"


schema = strawberry.Schema(query=Query, mutation=Mutation)
