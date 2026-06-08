import json
import uuid
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from models.transaction import Transaction, TransactionEvent, TransactionType, TransactionEventType
from models.membership import Membership
from models.analytics import CreatorAnalytics
from schemas.transaction import TransactionCreate, TransactionEventPayload


class TransactionService:
    
    @staticmethod
    def create_transaction(db: Session, transaction_data: TransactionCreate) -> Transaction:
        """Create a new transaction record."""
        transaction_id = str(uuid.uuid4())
        transaction = Transaction(
            transaction_id=transaction_id,
            viewer_id=transaction_data.viewer_id,
            creator_id=transaction_data.creator_id,
            transaction_type=transaction_data.transaction_type,
            amount=transaction_data.amount,
            status="pending"
        )
        db.add(transaction)
        db.commit()
        db.refresh(transaction)
        return transaction
    
    @staticmethod
    def process_payment(db: Session, transaction: Transaction) -> bool:
        """
        Process payment through Stripe.
        In a real implementation, this would call Stripe API.
        Returns True if payment successful, False otherwise.
        """
        try:
            # Placeholder for Stripe payment processing
            # In production: stripe.PaymentIntent.create(...)
            
            transaction.status = "completed"
            db.commit()
            
            # Create transaction event
            TransactionService.create_transaction_event(
                db,
                transaction.transaction_id,
                TransactionEventType.PAYMENT,
                transaction
            )
            
            # Update analytics
            TransactionService.update_creator_analytics(db, transaction)
            
            return True
        except Exception as e:
            transaction.status = "failed"
            db.commit()
            return False
    
    @staticmethod
    def create_transaction_event(
        db: Session,
        transaction_id: str,
        event_type: TransactionEventType,
        transaction: Transaction
    ) -> TransactionEvent:
        """Create a transaction event record."""
        event_id = str(uuid.uuid4())
        
        payload = {
            "event_type": event_type.value,
            "transaction_id": transaction_id,
            "viewer_id": transaction.viewer_id,
            "creator_id": transaction.creator_id,
            "amount": transaction.amount,
            "transaction_type": transaction.transaction_type.value,
            "timestamp": datetime.utcnow().isoformat(),
            "status": transaction.status
        }
        
        event = TransactionEvent(
            event_id=event_id,
            transaction_id=transaction_id,
            event_type=event_type,
            event_payload=json.dumps(payload)
        )
        db.add(event)
        db.commit()
        db.refresh(event)
        return event
    
    @staticmethod
    def update_creator_analytics(db: Session, transaction: Transaction) -> None:
        """Update creator analytics after transaction completion."""
        analytics = db.query(CreatorAnalytics).filter(
            CreatorAnalytics.creator_id == transaction.creator_id
        ).first()
        
        if not analytics:
            analytics = CreatorAnalytics(
                analytics_id=str(uuid.uuid4()),
                creator_id=transaction.creator_id,
                total_revenue=0.0,
                subscriber_count=0,
                total_gifts_received=0.0,
                total_superchat_revenue=0.0
            )
            db.add(analytics)
        
        # Update revenue based on transaction type
        if transaction.transaction_type == TransactionType.GIFT:
            analytics.total_gifts_received += transaction.amount
        elif transaction.transaction_type == TransactionType.SUPERCHAT:
            analytics.total_superchat_revenue += transaction.amount
        elif transaction.transaction_type == TransactionType.MEMBERSHIP:
            analytics.subscriber_count += 1
        
        analytics.total_revenue += transaction.amount
        db.commit()
    
    @staticmethod
    def create_membership(
        db: Session,
        transaction: Transaction,
        membership_length_days: int = 30
    ) -> Membership:
        """Create membership record for subscription."""
        membership_id = str(uuid.uuid4())
        end_date = datetime.utcnow() + timedelta(days=membership_length_days)
        
        membership = Membership(
            membership_id=membership_id,
            transaction_id=transaction.transaction_id,
            viewer_id=transaction.viewer_id,
            creator_id=transaction.creator_id,
            membership_length_days=membership_length_days,
            end_date=end_date,
            is_active=True
        )
        db.add(membership)
        db.commit()
        db.refresh(membership)
        return membership
    
    @staticmethod
    def get_transaction(db: Session, transaction_id: str) -> Transaction:
        """Fetch a transaction by ID."""
        return db.query(Transaction).filter(
            Transaction.transaction_id == transaction_id
        ).first()
    
    @staticmethod
    def get_transaction_events(db: Session, transaction_id: str) -> list:
        """Fetch all events for a transaction."""
        return db.query(TransactionEvent).filter(
            TransactionEvent.transaction_id == transaction_id
        ).all()
