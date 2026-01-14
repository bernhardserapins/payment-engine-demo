from sqlalchemy.orm import Session
from .models import Account, Transaction
from .webhooks import send_webhook

def create_account(db: Session, name: str, initial_balance: float):
    account = Account(name=name, balance=initial_balance)
    db.add(account)
    db.commit()
    db.refresh(account)
    return account


def delete_account(db: Session, account_id: int):
    account = db.query(Account).get(account_id)
    if account:
        db.delete(account)
        db.commit()
    else:
        raise ValueError("Account not found")    


def process_payment(db: Session, account_id: int, amount: float):
    account = db.query(Account).get(account_id)

    if not account:
        raise ValueError("Account not found")

    if account.balance < amount:
        raise ValueError("Insufficient funds")

    account.balance -= amount

    txn = Transaction(
        account_id=account.id,
        amount=amount,
        type="debit",
    )

    db.add(txn)
    db.commit()

    # simulate webhook
    send_webhook(
        event="payment.completed",
        payload={
            "account_id": account.id,
            "amount": amount,
            "balance": account.balance,
        },
    )

    return txn
