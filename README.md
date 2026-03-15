# Restaurant Order Management System

A GraphQL API built with FastAPI and Strawberry, backed by Neo4j Aura (Cloud Database), designed to manage restaurant operations including menu items, table status, order placement, and billing.

## Features

- **GraphQL API**: Modern API endpoint for managing all restaurant data.
- **Neo4j Aura Integration**: Real-time graph database for tracking complex relationships (Orders -> Tables -> Menu Items).
- **Menu Management**: Supports 100+ menu items across various categories (Main Course, Starters, Beverages, etc.).
- **Order Flow**: Handles order placement, inventory reduction, and status updates (Placed -> Completed).
- **Billing & Payments**: Integrated payment processing logic that frees up tables automatically upon payment.
- **Availability Validation**: Prevents ordering of out-of-stock or unavailable items.

## Tech Stack

- **FastAPI**: High-performance web framework.
- **Strawberry GraphQL**: Pythonic GraphQL implementation.
- **Neo4j**: Graph database for structured data.
- **Uvicorn**: ASGI server.

## Getting Started

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure Environment**:
   Create a `.env` file with your Neo4j credentials:
   ```env
   NEO4J_URI=your_neo4j_uri
   NEO4J_USER=your_username
   NEO4J_PASSWORD=your_password
   ```

3. **Seed the Database**:
   ```bash
   python seed_db.py
   ```

4. **Run the Server**:
   ```bash
   uvicorn main:app --reload
   ```
   Access the GraphQL playground at `http://localhost:8000/graphql`.

## Example Query

```graphql
query { 
  orderHistory { 
    id 
    tableId 
    status 
    totalAmount 
    items { 
      quantity 
      priceAtTime 
      menuItem { 
        name 
        category 
      } 
    } 
  } 
}
```
