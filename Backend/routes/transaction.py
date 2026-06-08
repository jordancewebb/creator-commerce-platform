from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models.transaction import Transaction
from services.transaction_service import TransactionService
from schemas.transaction import TransactionCreate, TransactionResponse

router = APIRouter(prefix="/api/transactions", tags=["transactions"])


@router.post("/", response_model=TransactionResponse)
async def create_transaction(
    transaction_data: TransactionCreate,
    db: Session = Depends(get_db)
):
    """Create a new transaction."""
    transaction = TransactionService.create_transaction(db, transaction_data)
    return transaction


@router.get("/{transaction_id}", response_model=TransactionResponse)
async def get_transaction(
    transaction_id: str,
    db: Session = Depends(get_db)
):
    """Get a transaction by ID."""
    transaction = TransactionService.get_transaction(db, transaction_id)
    if not transaction:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return transaction


@router.post("/{transaction_id}/process")
async def process_transaction(
    transaction_id: str,
    db: Session = Depends(get_db)
):
    """Process payment for a transaction."""
    transaction = TransactionService.get_transaction(db, transaction_id)
    if not transaction:
        raise HTTPException(status_code=404, detail="Transaction not found")
    
    success = TransactionService.process_payment(db, transaction)
    if not success:
        raise HTTPException(status_code=400, detail="Payment processing failed")
    
    return {"status": "success", "transaction_id": transaction_id}
