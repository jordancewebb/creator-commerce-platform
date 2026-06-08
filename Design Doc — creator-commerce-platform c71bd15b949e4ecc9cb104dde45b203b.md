# Design Doc — creator-commerce-platform

## Overview

A production-style platform that simulates YouTubes digital goods ecosystem

## Background

Creators need a scalable system that allows viewers to purchase gifts during livestream

## Goals & Non-Goals

**Goals:**

- Real time updates
- low latency
- reliable delivery
- Fraud prevention

**Non-Goals:**

- Actual Video
- Non-Super chats in large volume
- Completely rebuilding any live stream platform
- Live streaming at all
- Notification bar
- Subscribed Creator list

## Design

### Architecture

Describe the system architecture here.

- Frontend
    - React/Next.js
    - Stream Rooms
        - viewer
            - view page
            - gift button
            - gift
        - creator
            - start stream (establishes websocket server, creates room created event)
            - Timed Superchat display
            - Ability to link to viewer’s profile
    - Analytics page
    - Viewer Profile
    - Creator Profile ( analytics live in dashboard here)
    - Comment view
- Backend
    - Python
    - Need Websocket layer for
        - Live socket server is the stream room
        - Connections between viewers and creator as clients are the socket
            - will need event to register socket connection between room and client
            - In stream room layer viewer list, counts, comment list, super chat handling etc are handled in memory and not necessary to save to db
            - Event payloads are in json: ex for gift
                
                {
                "eventType": "gift_created",
                "streamId": "123",
                "giftId": "456",
                "username": "Alice",
                "giftType": "SuperGift",
                "amount": 5,
                "timestamp": "2026-06-07T12:00:00Z"
                }
                
            - then we send requests to services that make the db mutations
            
    - Need service layer for
        - transaction
            - this handles payment → Update analytics → add superchat for display/ establish membership
            - Do payment with Stripe or whatever
            - Create event
            - Event sends necessary payload to other services
        - Membership
            - Establish and monitor membership relationship
            - Update viewer sub count in analytics
        - Chat
            - Posts comments
            - Sends superchat data to front end
- Storage
    - Postgres

### Key Components

- Websockets will be necessary here for handling event messages for the 3 main paid systems
- Websockets also create stream rooms as connections between the viewer, creator, and broadcast event
- 

```
            ┌────────────────────┐
            │   WebSocket Layer  │
            │  (connection mgr)  │
            └─────────┬──────────┘
                      │
      ┌───────────────┼────────────────┐
      ▼               ▼                ▼
```

Viewer sockets   Creator sockets   Stream rooms
│
▼
Message router
│
▼
Gift events (from backend)

Flow:

Viewer buys item → Event Bus → Services → UI updates

### Data Model

#### Users

- userid
- username
- email
- created_date

#### Transactions

- transactionid
- viewerid(user)
- creatorid(user)
- transactiontype
- createdate

#### Memberships

- membershipid
- transactionid(user)
- viewerid(user)
- creatorid
- membershiplength
- enddate

Digital Goods

- Super Chats
    
    User can pay money attached to messages. These messages display the paid price and display for longer proportional to how much tip is attached
    
    - What could go wrong
    - How does that change requirements
- Gifts
    
    User can send creator money in real time which the creator and other viewers can see and react to
    
    - What could go wrong
    - How does that change requirements
- Membership purchases
    
    Think twitch subscription, user can watch with no ads for predetermined set of time by paying set price
    
    - What could go wrong
        - User could subscribe to a creator while membership is active
    - How does that change requirements
- Limited-time creator drops
    - What could go wrong
    - How does that change requirements

## Implementation Plan

1. 

## Open Questions

### 1. Who are the users?

Ask:

- Who interacts with the system?
    
    Users
    
    - Viewers
    - Creators
    - Administrators
    - To clarify, any user may be any of the types 3 depending on the stream room.
- What are they trying to accomplish?
    - Viewer buys gift
    - Creator receives gift
    - Viewer creates superchat
    - Creator recieves gift and can see super chat for length proportional
    - Viewer can purchase membership
    - Creator recieves membership fee, can see list of members, list has count that can be seen
- What is the happy path?

### 2. What are the core actions?

Ask:

- What actions can each user perform?
    - Viewers
        - Purchase gift
        - View Purchase History
    - Creators
        - Receive gift
        - View earnings
    - Administrators
        - Refund transaction
- What data is created?
    - User accounts
        - viewer
        - creator
        - administrator
    - Transactions
        - Transaction events so this can be tracked in real time
        - Records of transactions
            - Payment
            - Refund
            - Membership Purchase
            - superchat purchase
        - Records of transaction events
            - Payment of 3 types
            - Refund
    - Comments
        - contain the text and can be connected with superchats. Superchats are then essentially a relationship between comments and payments
    - Membership
        - Relationship between Viewer ,creator, and transaction.
        - When active (expiry date > today) user has special privileges (in this example none will exist but in practice usually an ad free experience)
        - Easier to denote this with “active” bit that will change via an event when the viewer views a creator and an active membership has hit expiry date
    - Creator analytics
        - Revenue
        - Subscriber count
- What data changes state?
    - Creator Analytics
    - Memberships

### 3. What absolutely must work?

- User can purchase gifts, super chats, and memberships
- Records must be recorded
- Creator receives gifts
- Viewer and Creator see event in real time
- Analytics are updated once transaction goes through

### 4. What qualities must the system have?

These are non-functional requirements.

Ask:

- How fast?
    - purchase latency < 500ms (half a second)
    - viewer and user see result of purchase in < 500ms
- How reliable?
    - 99.9% uptime
- How secure?
    - No duplicate purchases
        - Purchases must be unique(no duplicates and no new purchases can be made until confirmation that all processes succeeded.
- How scalable?
    - Supports 100k concurrent viewers

## References

- Local path: `C:\Users\jorda\Code\Learning\creator-commerce-platform`