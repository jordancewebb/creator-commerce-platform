# Getting Started Guide - Creator Commerce Platform

## Quick Start

### Prerequisites
- Python 3.10+
- Node.js 18+
- PostgreSQL 12+
- Git

## Backend Setup (Python/FastAPI)

### 1. Navigate to Backend
```bash
cd Backend
```

### 2. Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Setup PostgreSQL Database
```bash
# Create database (using psql or your favorite tool)
createdb creator_commerce_dev

# Or if using SQL shell:
# CREATE DATABASE creator_commerce_dev;
```

### 5. Configure Environment
```bash
# Copy example env file
cp .env.example .env

# Edit .env with your settings
# DATABASE_URL=postgresql://user:password@localhost:5432/creator_commerce_dev
```

### 6. Run Database Migrations
```bash
# Tables will be created automatically when you start the server
# The models are defined in Backend/models/ and Base.metadata.create_all() is called in main.py
```

### 7. Start Backend Server
```bash
python main.py
# or with uvicorn:
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Backend will be available at: `http://localhost:8000`
API Documentation: `http://localhost:8000/docs`

## Frontend Setup (React/Next.js)

### 1. Navigate to Frontend
```bash
cd Frontend
```

### 2. Install Dependencies
```bash
npm install
```

### 3. Configure Environment
```bash
# Copy example env file
cp .env.example .env.local

# Default values (edit if needed):
# NEXT_PUBLIC_API_URL=http://localhost:8000
# NEXT_PUBLIC_WS_URL=ws://localhost:8000
```

### 4. Start Development Server
```bash
npm run dev
```

Frontend will be available at: `http://localhost:3000`

## Project Structure Overview

```
creator-commerce-platform/
├── Backend/                    # Python FastAPI backend
│   ├── models/                # Database ORM models
│   ├── routes/                # API endpoints
│   ├── services/              # Business logic
│   ├── websocket_manager.py  # Real-time event manager
│   └── main.py               # Entry point
├── Frontend/                   # React/Next.js frontend
│   ├── src/
│   │   ├── app/              # Pages & layout
│   │   ├── components/       # React components
│   │   ├── hooks/            # Custom hooks (useWebSocket)
│   │   └── lib/              # API client & utilities
│   └── package.json
└── README.md
```

## Key Components

### WebSocket Manager
Handles real-time streaming events. Located at: `Backend/websocket_manager.py`

**Main methods:**
- `connect()` - Register WebSocket connection
- `disconnect()` - Close connection
- `broadcast_to_stream()` - Send to all users in stream
- `broadcast_gift_event()` - Send gift purchase event
- `broadcast_superchat_event()` - Send superchat event
- `broadcast_membership_event()` - Send membership event

### Transaction Service
Handles payment and transaction logic. Located at: `Backend/services/transaction_service.py`

**Main methods:**
- `create_transaction()` - Create transaction record
- `process_payment()` - Process Stripe payment
- `create_transaction_event()` - Log transaction event
- `update_creator_analytics()` - Update revenue metrics
- `create_membership()` - Create subscription record

### Database Models
Located in: `Backend/models/`
- **User** - Creators and viewers
- **Transaction** - Payment records
- **TransactionEvent** - Event audit log
- **Membership** - Subscriptions
- **Comment** - Chat messages
- **CreatorAnalytics** - Revenue tracking

## API Endpoints

### Transactions
```
POST   /api/transactions/                    Create transaction
GET    /api/transactions/{transaction_id}    Get transaction
POST   /api/transactions/{transaction_id}/process  Process payment
```

### WebSocket
```
WS     /api/streams/ws/{stream_id}/{user_id}/{username}/{user_type}  Connect to stream
GET    /api/streams/active                   List active streams
GET    /api/streams/{stream_id}              Get stream info
```

### Health
```
GET    /                                    Health check
GET    /health                              Status check
```

## WebSocket Event Examples

### Gift Event
```json
{
  "event_type": "gift_created",
  "stream_id": "stream_123",
  "gift_id": "gift_456",
  "username": "alice",
  "gift_type": "SuperGift",
  "amount": 5.00,
  "timestamp": "2026-06-07T12:00:00Z"
}
```

### SuperChat Event
```json
{
  "event_type": "superchat_created",
  "stream_id": "stream_123",
  "superchat_id": "sc_789",
  "username": "bob",
  "message": "Great stream!",
  "amount": 10.00,
  "display_duration_seconds": 300,
  "timestamp": "2026-06-07T12:01:00Z"
}
```

### Membership Event
```json
{
  "event_type": "membership_purchased",
  "stream_id": "stream_123",
  "username": "charlie",
  "membership_type": "monthly",
  "timestamp": "2026-06-07T12:02:00Z"
}
```

## Testing the Backend

### Using curl
```bash
# Health check
curl http://localhost:8000/

# Create transaction
curl -X POST http://localhost:8000/api/transactions/ \
  -H "Content-Type: application/json" \
  -d '{
    "viewer_id": "user_123",
    "creator_id": "creator_456",
    "transaction_type": "gift",
    "amount": 5.00
  }'

# Get transaction
curl http://localhost:8000/api/transactions/{transaction_id}

# Process payment
curl -X POST http://localhost:8000/api/transactions/{transaction_id}/process
```

### Using Swagger UI
Visit: `http://localhost:8000/docs`

## Environment Setup Details

### Backend (.env)
```
DATABASE_URL=postgresql://username:password@localhost:5432/creator_commerce_dev
SECRET_KEY=your-secret-key-change-this-in-production
STRIPE_SECRET_KEY=sk_test_your_stripe_key
STRIPE_PUBLIC_KEY=pk_test_your_stripe_key
DEBUG=True
```

### Frontend (.env.local)
```
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_WS_URL=ws://localhost:8000
```

## Troubleshooting

### Backend won't start
- Verify PostgreSQL is running: `psql -U postgres`
- Check DATABASE_URL in .env file
- Ensure all dependencies installed: `pip install -r requirements.txt`

### Frontend won't start
- Verify Node.js version: `node --version` (needs 18+)
- Clear cache: `rm -rf node_modules .next && npm install`
- Check port 3000 isn't in use

### WebSocket connection errors
- Verify backend is running on port 8000
- Check NEXT_PUBLIC_WS_URL in Frontend/.env.local
- Browser console will show connection details

### Database errors
- Ensure PostgreSQL user has CREATE privilege
- Check connection string format: `postgresql://user:password@host:port/dbname`
- Verify database exists: `psql -l`

## Next Steps

1. **Implement Authentication**
   - JWT token generation
   - User login/registration endpoints
   - Protected routes

2. **Add Stripe Integration**
   - Payment intent creation
   - Webhook handling
   - Refund processing

3. **Build Frontend Components**
   - Stream room UI
   - Creator profile dashboard
   - Payment modal
   - Real-time chat display

4. **Database Migrations**
   - Setup Alembic for schema versioning
   - Create migration scripts

5. **Testing**
   - Unit tests for services
   - Integration tests for API
   - WebSocket test scenarios

6. **Deployment**
   - Docker containerization
   - Environment configuration
   - CI/CD pipeline
   - Database backups

## Production Checklist

Before deploying to production:
- [ ] Change SECRET_KEY to secure random value
- [ ] Enable HTTPS/WSS
- [ ] Setup proper database backups
- [ ] Configure Stripe production keys
- [ ] Add comprehensive logging
- [ ] Setup monitoring and alerting
- [ ] Enable CORS properly (restrict origins)
- [ ] Implement rate limiting
- [ ] Add request validation
- [ ] Test load handling (100k concurrent viewers)

## Support & Documentation

- **Design Doc**: See `Design Doc — creator-commerce-platform.md`
- **API Docs**: `http://localhost:8000/docs` (when backend running)
- **FastAPI Docs**: https://fastapi.tiangolo.com/
- **Next.js Docs**: https://nextjs.org/docs
