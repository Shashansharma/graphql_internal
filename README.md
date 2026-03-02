# GraphQL Support Ticket System

This project implements a GraphQL API for managing customer support tickets, categories, priorities, and agent assignments using Python.

## Project Structure

- `app.py` - Main application entry point with GraphQL server
- `schema.graphql` - GraphQL schema definition
- `models.py` - Database models using SQLAlchemy
- `resolvers.py` - GraphQL resolvers
- `database.py` - Database configuration
- `requirements.txt` - Dependencies
- `populate_data.py` - Script to populate database with sample data
- `test_queries.py` - Test script to verify API functionality
- `QUERIES.md` - Collection of all GraphQL queries and mutations

## Dependencies

- ariadne - GraphQL implementation for Python
- sqlalchemy - SQL toolkit and ORM
- aiosqlite - Async SQLite driver
- python-dotenv - Environment variable management
- starlette - ASGI toolkit
- uvicorn - ASGI server

## Database Models

- **Ticket**: id, subject, description, status, priority, customer_id, assigned_to, created_at
- **Customer**: id, name, email, company
- **Agent**: id, name, email, team, availability
- **Category**: id, name, description
- **Comment**: id, ticket_id, author_id, content, created_at, is_internal
- **Attachment**: id, ticket_id, filename, file_url

## Running the Application

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Populate the database with sample data:
   ```bash
   python populate_data.py
   ```

3. Start the GraphQL server:
   ```bash
   python app.py
   ```

4. Access the GraphQL Playground at: http://localhost:8001/graphql

## Features

- Ticket management with status tracking (open, in_progress, resolved, closed)
- Priority levels (low, medium, high, urgent)
- Agent assignment and management
- Internal comments for agent communication
- Customer and category management
- Attachment support
- Time tracking for resolution

## Testing

The API includes all required test queries and mutations as specified in the requirements. See `QUERIES.md` for a complete list of available operations.