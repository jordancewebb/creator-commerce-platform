# Creator Commerce Platform

A production-style livestream digital goods marketplace inspired by YouTube's Super Chat and gift ecosystem.

## Project Structure

```
creator-commerce-platform/
├── Backend/                          # Python FastAPI Backend
│   ├── models/                       # SQLAlchemy ORM Models
│   │   ├── __init__.py
│   │   ├── user.py                  # User model (creators/viewers)
│   │   ├── transaction.py           # Transaction & TransactionEvent models
│   │   ├── membership.py            # Membership subscription model
│   │   ├── comment.py               # Chat comment model
│   │   └── analytics.py             # Creator analytics model
│   ├── schemas/                      # Pydantic request/response schemas
│   │   ├── __init__.py
│   │   ├── user.py                  # User schemas
│   │   └── transaction.py           # Transaction schemas
│   ├── services/                     # Business logic layer
│   │   ├── __init__.py
│   │   └── transaction_service.py   # Payment & transaction processing
│   ├── routes/                       # API endpoints
│   │   ├── __init__.py
│   │   ├── transaction.py           # Transaction endpoints
│   │   └── websocket.py             # WebSocket endpoints
│   ├── migrations/                   # Alembic database migrations
│   ├── main.py                       # FastAPI application entry point
│   ├── config.py                     # Configuration management
│   ├── database.py                   # Database setup & session management
│   ├── websocket_manager.py         # WebSocket connection manager
│   ├── requirements.txt              # Python dependencies
│   ├── .env.example                  # Environment variables template
│   └── .gitignore
│
├── Frontend/                         # React/Next.js Frontend
│   ├── src/
│   │   ├── app/                      # Next.js App Router
│   │   │   ├── layout.tsx           # Root layout
│   │   │   ├── page.tsx             # Home page
│   │   │   └── (routes)/            # Feature pages (stream rooms, profiles, etc)
│   │   ├── components/               # Reusable React components
│   │   ├── hooks/                    # Custom React hooks
│   │   │   └── useWebSocket.ts      # WebSocket hook for streams
│   │   ├── lib/                      # Utility functions
│   │   │   └── api.ts               # Axios API client
│   │   └── globals.css               # Global styles
│   ├── public/                       # Static assets
│   ├── package.json
│   ├── tsconfig.json
│   ├── next.config.js
│   ├── tailwind.config.js
│   ├── postcss.config.js
│   ├── .env.example
│   └── .gitignore
│
└── Design Doc — creator-commerce-platform.md  # Project requirements & design

```

## Technology Stack

### Backend
- **Framework**: FastAPI
- **Language**: Python 3.10+
- **Database**: PostgreSQL with SQLAlchemy ORM
- **Real-time**: WebSockets for live event broadcasting
- **Authentication**: JWT tokens (python-jose)
- **Payments**: Stripe integration
- **API Documentation**: Automatic with FastAPI/Swagger

### Frontend
- **Framework**: Next.js 14 with React 18
- **Language**: TypeScript
- **Styling**: Tailwind CSS
- **HTTP Client**: Axios
- **Real-time**: Native WebSocket API

## Database Schema

### Users Table
- `user_id` (PK)
- `username` (unique)
- `email` (unique)
- `password_hash`
- `created_at`, `updated_at`

### Transactions Table
- `transaction_id` (PK)
- `viewer_id` (FK)
- `creator_id` (FK)
- `transaction_type` (gift | superchat | membership | refund)
- `amount` (Float)
- `stripe_payment_intent_id`
- `status` (pending | completed | failed | refunded)
- `created_at`, `updated_at`

### TransactionEvents Table
- `event_id` (PK)
- `transaction_id` (FK)
- `event_type` (payment | refund | membership_created)
- `event_payload` (JSON)
- `created_at`

### Memberships Table
- `membership_id` (PK)
- `transaction_id` (FK)
- `viewer_id` (FK)
- `creator_id` (FK)
- `membership_length_days`
- `start_date`, `end_date`
- `is_active`
- `created_at`, `updated_at`

### Comments Table
- `comment_id` (PK)
- `stream_id`
- `viewer_id` (FK)
- `creator_id` (FK)
- `text`
- `transaction_id` (FK, optional for superchats)
- `created_at`

### CreatorAnalytics Table
- `analytics_id` (PK)
- `creator_id` (unique FK)
- `total_revenue`
- `subscriber_count`
- `total_gifts_received`
- `total_superchat_revenue`
- `created_at`, `updated_at`

## WebSocket Connection Manager

The `websocket_manager.py` handles real-time event broadcasting:

### Features
- **Stream Rooms**: Isolated WebSocket connections per stream
- **User Tracking**: Maintains viewer/creator connections per stream
- **Event Broadcasting**: 
  - `gift_created` - Gift purchase events
  - `superchat_created` - SuperChat message events
  - `membership_purchased` - New membership events
  - `user_connected/disconnected` - Connection state changes
- **Stream Statistics**: Real-time viewer counts and active streams

### Connection Flow
```
WebSocket Client
    ↓
/api/streams/ws/{stream_id}/{user_id}/{username}/{user_type}
    ↓
ConnectionManager.connect()
    ↓
Stream Room Dictionary
    ↓
broadcast_to_stream() or send_to_user()
    ↓
JSON Event Messages
```

## API Endpoints

### Transactions
- `POST /api/transactions/` - Create transaction
- `GET /api/transactions/{transaction_id}` - Get transaction
- `POST /api/transactions/{transaction_id}/process` - Process payment

### WebSocket
- `WS /api/streams/ws/{stream_id}/{user_id}/{username}/{user_type}` - Stream connection
- `GET /api/streams/active` - List active streams
- `GET /api/streams/{stream_id}` - Get stream info

### Health
- `GET /` - Health check
- `GET /health` - Health status

## Setup & Installation

### Backend Setup

1. **Create Python virtual environment**:
   ```bash
   cd Backend
   python -m venv venv
   venv\Scripts\activate  # Windows
   source venv/bin/activate  # macOS/Linux
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Setup PostgreSQL Database**:
   ```bash
   # Ensure PostgreSQL is installed and running
   # Create database: createdb creator_commerce_dev
   ```

4. **Configure environment**:
   ```bash
   cp .env.example .env
   # Edit .env with your database URL and API keys
   ```

5. **Run migrations** (Alembic):
   ```bash
   alembic upgrade head
   ```

6. **Start the server**:
   ```bash
   python main.py
   # or with uvicorn directly:
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

### Frontend Setup

1. **Install Node dependencies**:
   ```bash
   cd Frontend
   npm install
   ```

2. **Configure environment**:
   ```bash
   cp .env.example .env.local
   # Edit .env.local with API URLs
   ```

3. **Run development server**:
   ```bash
   npm run dev
   ```
   Access at `http://localhost:3000`

## Transaction Flow

### Payment Processing
```
1. Client initiates transaction (gift/superchat/membership)
2. Frontend calls POST /api/transactions/ → Transaction created with status="pending"
3. Frontend requests payment processing → POST /api/transactions/{id}/process
4. Backend processes Stripe payment
5. On success:
   - Transaction status → "completed"
   - TransactionEvent created
   - Creator analytics updated
   - WebSocket broadcast to stream room
6. Client receives real-time update via WebSocket
```

### Event Broadcasting
```
Transaction Service
    ↓
Create TransactionEvent
    ↓
Publish to WebSocket Manager
    ↓
broadcast_to_stream()
    ↓
All connected viewers/creator receive update
```

## Key Features

### For Viewers
- Purchase gifts in real-time
- Send superchats with custom messages
- Purchase creator memberships
- View purchase history
- See real-time analytics updates

### For Creators
- Receive gift notifications
- View superchat messages
- Monitor membership subscribers
- Track revenue analytics
- See real-time viewer activity

### System Requirements (Non-Functional)
- **Latency**: < 500ms purchase-to-display
- **Uptime**: 99.9%
- **Scalability**: 100k concurrent viewers
- **Security**: No duplicate purchases, unique transaction IDs, Stripe validation

## WebSocket Manager Usage

### Connecting a client:
```python
await manager.connect(
    websocket=websocket,
    stream_id="stream_123",
    user_id="user_456",
    username="john_doe",
    user_type="viewer"  # or "creator"
)
```

### Broadcasting events:
```python
await manager.broadcast_gift_event(
    stream_id="stream_123",
    gift_data={
        "username": "john_doe",
        "gift_type": "SuperGift",
        "amount": 5.00
    }
)
```

### Getting stream info:
```python
info = manager.get_stream_info("stream_123")
active_streams = manager.get_active_streams()
```

## Next Steps

1. Set up PostgreSQL database
2. Create Alembic migrations
3. Implement authentication (JWT)
4. Build stream room UI components
5. Implement Stripe payment integration
6. Add analytics dashboard for creators
7. Create comprehensive test suite
8. Deploy to production environment

## Environment Variables

### Backend (.env)
```
DATABASE_URL=postgresql://user:password@localhost:5432/creator_commerce_dev
SECRET_KEY=your-secret-key-change-in-production
STRIPE_SECRET_KEY=sk_test_...
STRIPE_PUBLIC_KEY=pk_test_...
DEBUG=True
```

### Frontend (.env.local)
```
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_WS_URL=ws://localhost:8000
```

## License

MIT
